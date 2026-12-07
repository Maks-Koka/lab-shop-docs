"""Printable documents of an order (composition version: no inheritance)."""
from app.documents.document_formatter import DocumentFormatter
from app.documents.invoice_document import InvoiceDocument
from app.documents.vat_invoice_document import VatInvoiceDocument


def build_documents(order):
    formatter = DocumentFormatter("UAH")
    invoice = InvoiceDocument(order, formatter)
    return {
        "InvoiceDocument": invoice,
        "VatInvoiceDocument": VatInvoiceDocument(invoice, formatter),
    }
