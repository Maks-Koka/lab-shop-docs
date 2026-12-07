from app.contracts import AuditLog, PaymentGateway
from app.dto import Order, PaymentResult


class PaymentService:
    """Single responsibility: take and return money, keeping an audit record."""

    def __init__(self, gateway: PaymentGateway, audit: AuditLog):
        self._gateway = gateway
        self._audit = audit

    def pay(self, order: Order) -> PaymentResult:
        result = self._gateway.charge(order.order_id, order.total)
        self._audit.record("paid", order.order_id, order.total)
        return result

    def refund(self, order: Order) -> PaymentResult:
        result = self._gateway.refund(order.order_id, order.total)
        self._audit.record("refunded", order.order_id, order.total)
        return result
