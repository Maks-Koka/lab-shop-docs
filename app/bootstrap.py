"""Composition root: the ONLY place where concrete classes are created and injected.

This is a plain function, not a class: its job is to wire the objects together
(Dependency Injection through constructors).
"""
from app.checkout.checkout import CheckoutService
from app.checkout.fulfillment import FulfillmentService
from app.checkout.invoicing import InvoiceService
from app.checkout.notifications import NotificationService
from app.checkout.payments import PaymentService
from app.checkout.pricing import OrderPricingService
from app.payment_client import PaymentClient
from app.services.audit import AuditTrail, EventLogger
from app.services.currency import CurrencyConverter
from app.services.discount import DiscountService
from app.services.inventory import InventoryService
from app.services.invoice import InvoiceBuilder
from app.services.loyalty import LoyaltyProgram
from app.services.notifications import EmailSender, SmsSender
from app.services.repository import OrderRepository
from app.services.shipping import ShippingCalculator
from app.services.tax import TaxService


def build_shop():
    store = OrderRepository()
    pricing = OrderPricingService(TaxService(0.2), DiscountService(), ShippingCalculator(), CurrencyConverter())
    payments = PaymentService(PaymentClient(), AuditTrail())
    notifications = NotificationService(EmailSender(), SmsSender())
    fulfillment = FulfillmentService(InventoryService(), store, LoyaltyProgram())
    checkout = CheckoutService(pricing, payments, fulfillment, notifications, EventLogger())
    invoices = InvoiceService(store, pricing, InvoiceBuilder())
    return {"store": store, "pricing": pricing, "checkout": checkout,
            "invoices": invoices, "notifications": notifications}
