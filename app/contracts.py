"""Abstract contracts (interfaces) of the order module.

typing.Protocol is the Python way to describe an interface: a class "implements"
the contract simply by having the same methods, without inheriting from it.
New services depend ONLY on these contracts, never on concrete classes.
"""
from typing import Protocol

from app.dto import Order, PaymentResult, PriceQuote


# ---- low-level contracts (implemented by app/services/* and app/payment_client.py)
class TaxPolicy(Protocol):
    def calculate_tax(self, amount: float, region: str) -> float: ...


class DiscountPolicy(Protocol):
    def apply(self, amount: float, code: str) -> float: ...


class ShippingPolicy(Protocol):
    def cost(self, region: str, subtotal: float) -> float: ...


class CurrencyPolicy(Protocol):
    def convert(self, amount: float, currency: str) -> float: ...


class PaymentGateway(Protocol):
    def charge(self, order_id: int, amount: float) -> PaymentResult: ...

    def refund(self, order_id: int, amount: float) -> PaymentResult: ...


class AuditLog(Protocol):
    def record(self, event: str, order_id: int, amount: float) -> None: ...


class EventLog(Protocol):
    def log(self, message: str) -> None: ...


class EmailChannel(Protocol):
    def send(self, to: str, subject: str, body: str) -> bool: ...


class SmsChannel(Protocol):
    def send(self, phone: str, text: str) -> bool: ...


class StockPort(Protocol):
    def reserve(self, items: list) -> None: ...

    def release(self, items: list) -> None: ...


class OrderStore(Protocol):
    def save(self, order: Order) -> None: ...

    def get(self, order_id: int) -> Order: ...


class LoyaltyPort(Protocol):
    def add_points(self, email: str, amount: float) -> int: ...


class InvoiceRenderer(Protocol):
    def build(self, order: Order, net: float, tax: float) -> str: ...


# ---- high-level contracts (implemented by app/checkout/*)
class PricingPort(Protocol):
    def quote(self, order: Order, currency: str = "UAH") -> PriceQuote: ...


class PaymentPort(Protocol):
    def pay(self, order: Order) -> PaymentResult: ...

    def refund(self, order: Order) -> PaymentResult: ...


class FulfillmentPort(Protocol):
    def complete(self, order: Order) -> None: ...

    def find(self, order_id: int) -> Order: ...

    def cancel(self, order_id: int) -> Order: ...


class NotificationPort(Protocol):
    def order_paid(self, order: Order) -> None: ...

    def order_cancelled(self, order: Order) -> None: ...

    def reminder(self, order: Order) -> bool: ...
