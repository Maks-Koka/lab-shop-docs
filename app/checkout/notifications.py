from app.contracts import EmailChannel, SmsChannel
from app.dto import Order


class NotificationService:
    """Single responsibility: tell the customer what happened with the order."""

    def __init__(self, email: EmailChannel, sms: SmsChannel):
        self._email = email
        self._sms = sms

    def order_paid(self, order: Order) -> None:
        self._email.send(order.customer_email, "Order paid", f"Order {order.order_id}: {order.total}")
        self._sms.send(order.customer_phone, f"Order {order.order_id} paid")

    def order_cancelled(self, order: Order) -> None:
        self._email.send(order.customer_email, "Order cancelled", f"Refund: {order.total}")
        self._sms.send(order.customer_phone, f"Order {order.order_id} cancelled")

    def reminder(self, order: Order) -> bool:
        self._sms.send(order.customer_phone, f"Order {order.order_id} is waiting")
        return self._email.send(order.customer_email, "Reminder", f"Order {order.order_id} is waiting")
