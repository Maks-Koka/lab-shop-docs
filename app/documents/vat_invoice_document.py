from app.documents.document_formatter import DocumentFormatter
from app.documents.invoice_document import InvoiceDocument


class VatInvoiceDocument:
    """VAT invoice WITHOUT inheritance: the former parent (InvoiceDocument) is a private field."""

    VAT_RATE = 0.2

    def __init__(self, invoice: InvoiceDocument, formatter: DocumentFormatter, vat_number="UA1234567890"):
        self._invoice = invoice  # former parent class -> delegate object
        self._formatter = formatter
        self._vat_number = vat_number

    def net_amount(self):
        return self._invoice.total()

    def vat_amount(self):
        return round(self.net_amount() * self.VAT_RATE, 2)

    def gross_amount(self):
        return round(self.net_amount() + self.vat_amount(), 2)

    def render(self):
        header = f"VAT INVOICE {self._invoice.number()} | VAT No {self._vat_number}"
        vat_line = f"VAT {int(self.VAT_RATE * 100)}%: {self._formatter.money(self.vat_amount())}"
        footer = f"Net: {self._formatter.money(self.net_amount())} | Gross: {self._formatter.money(self.gross_amount())}"
        return self._formatter.render(header, [*self._invoice.lines(), vat_line], footer)
