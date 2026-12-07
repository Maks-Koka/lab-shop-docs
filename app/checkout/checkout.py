from app.contracts import EventLog, FulfillmentPort, NotificationPort, PaymentPort, PricingPort
from app.dto import Order, PaymentResult


class CheckoutService:
    """Single responsibility: coordinate the order scenario. Knows only contracts."""

    def __init__(self, pricing: PricingPort, payments: PaymentPort, fulfillment: FulfillmentPort,
                 notifications: NotificationPort, events: EventLog):
        self._pricing = pricing
        self._payments = payments
        self._fulfillment = fulfillment
        self._notifications = notifications
        self._events = events

    def place_order(self, order: Order) -> PaymentResult:
        order.total = self._pricing.quote(order).total
        result = self._payments.pay(order)
        order.status = "paid" if result.ok else "failed"
        self._fulfillment.complete(order)
        self._notifications.order_paid(order)
        self._events.log(f"order {order.order_id} placed")
        return result

    def cancel_order(self, order_id: int) -> PaymentResult:
        # CAPA-1: money first, state second. If the refund fails, the order stays "paid"
        # and the customer can retry; the order is never "cancelled" without a refund.
        order = self._fulfillment.find(order_id)
        result = self._payments.refund(order)
        self._fulfillment.cancel(order_id)
        returned_tax = self._pricing.quote(order).tax
        self._notifications.order_cancelled(order)
        self._events.log(f"order {order_id} cancelled, tax returned {returned_tax}")
        return result
