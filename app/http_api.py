"""HTTP REST layer of the Lab Shop (standard library only).

Endpoints (contract: ``docs/api/openapi.yaml``):

* ``GET    /health``                   -- liveness probe
* ``POST   /api/v1/quote``             -- price quote of a cart
* ``POST   /api/v1/orders``            -- place an order and charge the payment
* ``GET    /api/v1/orders/{id}/invoice`` -- text invoice of a saved order
* ``DELETE /api/v1/orders/{id}``       -- cancel an order and refund the payment

Run:  ``python -m app.http_api``  (port 8000, env ``PORT`` overrides).
"""
import json
import math
import os
import re
from dataclasses import asdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from app.bootstrap import build_shop
from app.dto import CartItem, Order, Product
from app.payment_client import PaymentClient, PaymentUnavailable

API_VERSION = "1.3.0"  # application release (contract version: info.version in openapi.yaml)
REGIONS = ("kyiv", "lviv", "odesa", "chernivtsi")
CURRENCIES = ("UAH", "USD", "EUR")
MAX_PRICE = 1_000_000
MAX_QUANTITY = 1000
MAX_ORDER_ID = 2_147_483_647

_shop = build_shop()


class ApiError(Exception):
    """Error that is rendered as the common ``Error`` object of the contract."""

    def __init__(self, status, code, message):
        super().__init__(message)
        self.status = status
        self.code = code
        self.message = message


def parse_order(body):
    """Validate a JSON body and turn it into an :class:`app.dto.Order`."""
    if not isinstance(body, dict):
        raise ApiError(400, "VALIDATION_ERROR", "Request body must be a JSON object")
    for name in ("order_id", "customer_email", "region", "items"):
        if name not in body:
            raise ApiError(400, "VALIDATION_ERROR", f"Field '{name}' is required")
    if body["region"] not in REGIONS:
        raise ApiError(400, "VALIDATION_ERROR", f"Unknown region '{body['region']}'")
    if not isinstance(body["items"], list) or not body["items"]:
        raise ApiError(400, "VALIDATION_ERROR", "Field 'items' must be a non-empty array")
    if not isinstance(body["order_id"], int) or not 1 <= body["order_id"] <= MAX_ORDER_ID:
        raise ApiError(400, "VALIDATION_ERROR", f"Field 'order_id' must be an integer in 1..{MAX_ORDER_ID}")
    order = Order(int(body["order_id"]), body["customer_email"], body.get("customer_phone", ""),
                  body["region"], discount_code=body.get("discount_code", ""))
    for raw in body["items"]:
        try:
            product = Product(raw["sku"], raw["name"], float(raw["price"]))
            quantity = int(raw["quantity"])
        except (KeyError, TypeError, ValueError) as exc:
            raise ApiError(400, "VALIDATION_ERROR", f"Bad cart item: {exc}") from exc
        if not 1 <= quantity <= MAX_QUANTITY:
            raise ApiError(400, "VALIDATION_ERROR", f"Item quantity must be in 1..{MAX_QUANTITY}")
        if not (math.isfinite(product.price) and 0 <= product.price <= MAX_PRICE):
            raise ApiError(400, "VALIDATION_ERROR", f"Item price must be in 0..{MAX_PRICE}")
        order.items.append(CartItem(product, quantity))
    return order


def get_saved_order(order_id):
    """Return a stored order or raise 404."""
    try:
        return _shop["store"].get(order_id)
    except KeyError as exc:
        raise ApiError(404, "ORDER_NOT_FOUND", f"Order {order_id} not found") from exc


class Handler(BaseHTTPRequestHandler):
    """Routes HTTP requests to the application services."""

    server_version = "LabShop/" + API_VERSION

    # ---- helpers -------------------------------------------------------
    def _send(self, status, payload, content_type="application/json", headers=None):
        data = payload if isinstance(payload, bytes) else json.dumps(payload, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        for key, value in (headers or {}).items():
            self.send_header(key, value)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        self.wfile.write(data)

    def _body(self):
        length = int(self.headers.get("Content-Length") or 0)
        try:
            return json.loads(self.rfile.read(length) or b"null")
        except json.JSONDecodeError as exc:
            raise ApiError(400, "VALIDATION_ERROR", f"Malformed JSON: {exc.msg}") from exc

    def _dispatch(self, method):
        path = self.path.split("?")[0]
        try:
            if method == "GET" and path == "/health":
                # PA-1: health reflects the external payment gateway, so ShopHealthDegraded can fire
                if not PaymentClient().ping():
                    return self._send(503, {"status": "degraded", "version": API_VERSION, "payment_gateway": "down"})
                return self._send(200, {"status": "ok", "version": API_VERSION, "payment_gateway": "up"})
            if method == "POST" and path == "/api/v1/quote":
                body = self._body()
                order = parse_order(body)
                currency = body.get("currency", "UAH")
                if currency not in CURRENCIES:
                    raise ApiError(400, "VALIDATION_ERROR", f"Unsupported currency '{currency}'")
                return self._send(200, asdict(_shop["pricing"].quote(order, currency)))
            if method == "POST" and path == "/api/v1/orders":
                order = parse_order(self._body())
                if order.order_id in _shop["store"].orders:
                    raise ApiError(409, "ORDER_EXISTS", f"Order {order.order_id} already exists")
                result = _shop["checkout"].place_order(order)
                return self._send(201, {"order_id": order.order_id, "status": order.status,
                                        "total": order.total, "payment": asdict(result)})
            match = re.fullmatch(r"/api/v1/orders/(\d+)/invoice", path)
            if method == "GET" and match:
                order_id = int(match.group(1))
                get_saved_order(order_id)
                return self._send(200, {"order_id": order_id, "invoice": _shop["invoices"].invoice(order_id)})
            match = re.fullmatch(r"/api/v1/orders/(\d+)", path)
            if method == "DELETE" and match:
                order_id = int(match.group(1))
                order = get_saved_order(order_id)
                if order.status == "cancelled":
                    raise ApiError(409, "ORDER_ALREADY_CANCELLED", f"Order {order_id} is already cancelled")
                result = _shop["checkout"].cancel_order(order_id)
                return self._send(200, {"order_id": order_id, "status": "cancelled", "refund": asdict(result)})
            raise ApiError(404, "NOT_FOUND", f"No route for {method} {path}")
        except ApiError as err:
            return self._send(err.status, {"code": err.code, "message": err.message})
        except PaymentUnavailable as exc:  # CAPA-2: typed, fast, documented error instead of a hanging 500
            self.log_error("payment gateway unavailable: %s", exc)
            return self._send(503, {"code": "PAYMENT_UNAVAILABLE", "message": f"{exc}; nothing was charged or refunded, retry later"},
                              headers={"Retry-After": "30"})
        except Exception as exc:  # noqa: BLE001  -- last-resort handler, see RB-001
            self.log_error("internal error: %r", exc)
            return self._send(500, {"code": "INTERNAL_ERROR", "message": str(exc)})

    # ---- HTTP verbs ----------------------------------------------------
    def do_OPTIONS(self):  # noqa: N802  (CORS preflight for Swagger UI)
        self._send(204, b"")

    def do_GET(self):  # noqa: N802
        self._dispatch("GET")

    def do_POST(self):  # noqa: N802
        self._dispatch("POST")

    def do_DELETE(self):  # noqa: N802
        self._dispatch("DELETE")


def main():
    port = int(os.environ.get("PORT", "8000"))
    print(f"Lab Shop API {API_VERSION} on http://localhost:{port}")
    ThreadingHTTPServer.allow_reuse_address = False  # fail loudly if the port is already taken
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()


if __name__ == "__main__":
    main()
