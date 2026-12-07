"""Public entry points of the shop (used by the smoke test)."""
from app.bootstrap import build_shop

_shop = build_shop()


def quote(order):
    return _shop["pricing"].quote(order).total


def quote_in(order, currency):
    return _shop["pricing"].quote(order, currency).converted


def place(order):
    return _shop["checkout"].place_order(order)


def cancel(order_id):
    return _shop["checkout"].cancel_order(order_id)


def invoice(order_id):
    return _shop["invoices"].invoice(order_id)


def remind(order_id):
    return _shop["notifications"].reminder(_shop["store"].get(order_id))
