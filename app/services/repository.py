"""Order storage.

In-memory by default.  When the environment variable ``SHOP_DATA_FILE`` is set
(RFC-001), every ``save`` writes an atomic JSON snapshot of all orders to that
file and the repository is re-loaded from it on start-up.
"""
import json
import os
from dataclasses import asdict
from pathlib import Path

from app.dto import CartItem, Order, Product

SCHEMA_VERSION = 1


def _order_from_dict(raw):
    items = [CartItem(Product(**i["product"]), i["quantity"]) for i in raw.pop("items")]
    return Order(items=items, **raw)


class OrderRepository:
    def __init__(self, data_file=None):
        self.orders = {}
        path = data_file or os.environ.get("SHOP_DATA_FILE")
        self.data_file = Path(path) if path else None
        if self.data_file and self.data_file.exists():
            self.load()

    def save(self, order):
        self.orders[order.order_id] = order
        if self.data_file:
            self.flush()

    def get(self, order_id):
        return self.orders[order_id]

    def flush(self):
        """Atomic write: temp file + rename, so a crash never leaves half a file."""
        payload = {"schema_version": SCHEMA_VERSION, "orders": [asdict(o) for o in self.orders.values()]}
        tmp = self.data_file.with_suffix(".tmp")
        tmp.parent.mkdir(parents=True, exist_ok=True)
        tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
        os.replace(tmp, self.data_file)

    def load(self):
        payload = json.loads(self.data_file.read_text(encoding="utf-8"))
        self.orders = {o["order_id"]: _order_from_dict(o) for o in payload["orders"]}
