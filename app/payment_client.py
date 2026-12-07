"""Infrastructure layer: client of an external payment gateway (simulated)."""
import os
import time
from pathlib import Path

from app.dto import PaymentRequest, PaymentResult


class PaymentClient:
    def __init__(self, fee_percent=2.75, fee_fixed=5.0):
        self._fee_percent = fee_percent
        self._fee_fixed = fee_fixed

    def _gateway(self):
        # Chaos hook (Lab 12): the remote gateway is unreachable while the fault file exists.
        fault = os.environ.get("PAYMENT_GATEWAY_FAULT_FILE")
        if fault and Path(fault).exists():
            time.sleep(5)  # TCP connect hangs until the OS gives up
            raise ConnectionError("payment gateway unreachable: connect timeout")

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
