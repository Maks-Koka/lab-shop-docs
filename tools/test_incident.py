"""Regression test of INC-001 (payment gateway outage on the legacy PaymentClient).

Reproduces the incident in-process and asserts the behaviour required by CAPA-1..3:
  * a cancel during the outage must NOT mark the order cancelled without a refund;
  * the API answers 503 PAYMENT_UNAVAILABLE (contract error object) fast, not a hanging 500;
  * /health reports the gateway as degraded so the alert ShopHealthDegraded can fire.
Usage:  python tools/test_incident.py      (exit code 1 = incident reproduced)
"""
import json
import os
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
FAULT = Path(tempfile.gettempdir()) / "labshop-gateway.down"
os.environ["PAYMENT_GATEWAY_FAULT_FILE"] = str(FAULT)
os.environ.setdefault("PAYMENT_GATEWAY_TIMEOUT", "1")

from app import http_api  # noqa: E402

GREEN, RED, RESET = "\033[1;32m", "\033[1;31m", "\033[0m"


def call(base, method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(base + path, data=data, method=method)
    started = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, json.loads(r.read() or b"{}"), time.perf_counter() - started
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"{}"), time.perf_counter() - started


def main():
    FAULT.unlink(missing_ok=True)
    server = ThreadingHTTPServer(("127.0.0.1", 0), http_api.Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_address[1]}"
    order = {"order_id": 9001, "customer_email": "t@mail.com", "region": "kyiv",
             "items": [{"sku": "SKU-1", "name": "Keyboard", "price": 900, "quantity": 1}]}
    checks = []
    status, _, _ = call(base, "POST", "/api/v1/orders", order)
    checks.append(("setup: order placed while gateway is up", status == 201, status))

    FAULT.touch()
    try:
        status, body, took = call(base, "DELETE", "/api/v1/orders/9001")
        checks.append(("cancel during outage -> 503 PAYMENT_UNAVAILABLE", status == 503
                       and body.get("code") == "PAYMENT_UNAVAILABLE", f"{status} {body}"))
        checks.append(("cancel fails fast (< 3 s, gateway timeout)", took < 3, f"{took:.1f}s"))
        stored = http_api._shop["store"].get(9001).status
        checks.append(("order is NOT cancelled without refund", stored == "paid", f"status={stored}"))
        status, body, _ = call(base, "POST", "/api/v1/orders", dict(order, order_id=9002))
        checks.append(("new order during outage -> 503, not saved", status == 503
                       and 9002 not in http_api._shop["store"].orders, f"{status} {body}"))
        status, body, _ = call(base, "GET", "/health")
        checks.append(("/health reports degraded gateway", status == 503
                       and body.get("payment_gateway") == "down", f"{status} {body}"))
    finally:
        FAULT.unlink(missing_ok=True)
    status, body, _ = call(base, "DELETE", "/api/v1/orders/9001")
    checks.append(("after recovery: cancel with refund -> 200", status == 200, f"{status}"))
    server.shutdown()

    failed = 0
    for name, ok, detail in checks:
        failed += not ok
        print(f"{GREEN + 'PASS' if ok else RED + 'FAIL'}{RESET}  {name:48} [{detail}]")
    print(f"{RED}RESULT: INC-001 reproduced, {failed} check(s) failed{RESET}" if failed
          else f"{GREEN}RESULT: INC-001 regression test PASS ({len(checks)} checks){RESET}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
