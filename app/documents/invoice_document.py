from app.documents.document_formatter import DocumentFormatter


class InvoiceDocument:
    """Invoice WITHOUT inheritance: the former parent is a private field (_formatter)."""

    TAX_RATE = 0.2

    def __init__(self, order, formatter: DocumentFormatter):
        self._order = order
        self._formatter = formatter  # composition + Dependency Injection through the constructor

    def number(self):
        return f"INV-{self._order.order_id:05d}"

    def total(self):
        return round(sum(item.line_total() for item in self._order.items), 2)

    def tax_amount(self):
        return round(self.total() * self.TAX_RATE, 2)

    def lines(self):
        return [self._formatter.line(f"[{i.product.sku}] {i.product.name}: {i.quantity} pcs", i.line_total())
                for i in self._order.items]

    def render(self):
        customer = self._order.customer_email.split("@")[0]
        header = f"INVOICE {self.number()} | customer: {customer}"
        to_pay = self.total() + self.tax_amount()
        footer = (f"Tax: {self._formatter.money(self.tax_amount())} | "
                  f"To pay: {self._formatter.money(to_pay)} | pay within 14 days")
        return self._formatter.render(header, self.lines(), footer)
