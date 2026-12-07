from app.contracts import CurrencyPolicy, DiscountPolicy, ShippingPolicy, TaxPolicy
from app.dto import Order, PriceQuote


class OrderPricingService:
    """Single responsibility: calculate the price of an order."""

    def __init__(self, tax: TaxPolicy, discounts: DiscountPolicy, shipping: ShippingPolicy,
                 currency: CurrencyPolicy):
        self._tax = tax
        self._discounts = discounts
        self._shipping = shipping
        self._currency = currency

    def quote(self, order: Order, currency: str = "UAH") -> PriceQuote:
        subtotal = round(sum(item.line_total() for item in order.items), 2)
        discounted = self._discounts.apply(subtotal, order.discount_code)
        tax = self._tax.calculate_tax(discounted, order.region)  # the ONLY place that calls the tax rule
        shipping = self._shipping.cost(order.region, discounted)
        total = round(discounted + tax + shipping, 2)
        return PriceQuote(subtotal, discounted, tax, shipping, total,
                          self._currency.convert(total, currency), currency)
