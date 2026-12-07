from app.contracts import LoyaltyPort, OrderStore, StockPort
from app.dto import Order


class FulfillmentService:
    """Single responsibility: stock, order storage and loyalty points of an order."""

    def __init__(self, stock: StockPort, store: OrderStore, loyalty: LoyaltyPort):
        self._stock = stock
        self._store = store
        self._loyalty = loyalty

    def complete(self, order: Order) -> None:
        self._stock.reserve(order.items)
        self._store.save(order)
        self._loyalty.add_points(order.customer_email, order.total)

    def find(self, order_id: int) -> Order:
        return self._store.get(order_id)

    def cancel(self, order_id: int) -> Order:
        order = self._store.get(order_id)
        self._stock.release(order.items)
        self._loyalty.add_points(order.customer_email, -order.total)
        order.status = "cancelled"
        self._store.save(order)
        return order
