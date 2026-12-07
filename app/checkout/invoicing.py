from app.contracts import InvoiceRenderer, OrderStore, PricingPort


class InvoiceService:
    """Single responsibility: build the invoice of a saved order."""

    def __init__(self, store: OrderStore, pricing: PricingPort, renderer: InvoiceRenderer):
        self._store = store
        self._pricing = pricing
        self._renderer = renderer

    def invoice(self, order_id: int) -> str:
        order = self._store.get(order_id)
        quote = self._pricing.quote(order)
        return self._renderer.build(order, quote.discounted + quote.shipping, quote.tax)
