"""Utility / DTO layer: plain data objects that travel between layers."""
from dataclasses import dataclass, field


@dataclass
class Product:
    sku: str
    name: str
    price: float


@dataclass
class CartItem:
    product: Product
    quantity: int

    def line_total(self):
        return self.product.price * self.quantity


@dataclass
class Order:
    order_id: int
    customer_email: str
    customer_phone: str
    region: str
    items: list = field(default_factory=list)
    discount_code: str = ""
    status: str = "new"
    total: float = 0.0


@dataclass
class PaymentRequest:
    order_id: int
    amount_cents: int
    currency: str = "UAH"


@dataclass
class PaymentResult:
    ok: bool
    transaction_id: str
    amount: float
    fee: float


@dataclass
class PriceQuote:
    subtotal: float
    discounted: float
    tax: float
    shipping: float
    total: float
    converted: float
    currency: str
