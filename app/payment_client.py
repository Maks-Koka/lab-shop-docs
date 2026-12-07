"""Infrastructure layer: client of an external payment gateway (simulated)."""
import os
import time
from pathlib import Path

from app.dto import PaymentRequest, PaymentResult


class PaymentUnavailable(Exception):
    """The payment gateway did not answer within the timeout (CAPA-2). Nothing was charged or refunded."""


class PaymentClient:
    def __init__(self, fee_percent=2.75, fee_fixed=5.0, timeout=None):
        self._fee_percent = fee_percent
        self._fee_fixed = fee_fixed
        # CAPA-2: every gateway call is bounded by a timeout (seconds)
        self._timeout = float(timeout or os.environ.get("PAYMENT_GATEWAY_TIMEOUT", "3"))

    def _gateway(self):
        # Chaos hook (Lab 12): the remote gateway is unreachable while the fault file exists.
        fault = os.environ.get("PAYMENT_GATEWAY_FAULT_FILE")
        if fault and Path(fault).exists():
            time.sleep(min(5, self._timeout))  # the connect would hang 5 s; we give up after the timeout
            raise PaymentUnavailable(f"payment gateway did not answer in {self._timeout:g}s")

    def ping(self):
        """PA-1: lightweight availability probe used by /health."""
        fault = os.environ.get("PAYMENT_GATEWAY_FAULT_FILE")
        return not (fault and Path(fault).exists())

    def charge(self, order_id, amount):
        self._gateway()
        request = PaymentRequest(order_id, int(round(amount * 100)))
        fee = round(amount * self._fee_percent / 100 + self._fee_fixed, 2)
        return PaymentResult(request.amount_cents > 0, f"tx-{order_id}", amount, fee)

    def refund(self, order_id, amount):
        self._gateway()
        request = PaymentRequest(order_id, -int(round(amount * 100)))
        fee = round(self._fee_fixed - amount * self._fee_percent / 100, 2)
        return PaymentResult(request.amount_cents < 0, f"rf-{order_id}", -amount, fee)
