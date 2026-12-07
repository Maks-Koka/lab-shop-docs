"""Controlled outage of the payment gateway + synthetic customer traffic (Lab 12, INC-001).

Usage: python tools/chaos_payment_outage.py --api http://127.0.0.1:8080 --fault data/gateway.down --minutes 2
Prints every request with a UTC timestamp so the Incident Report can be built from the log.
"""
import argparse
import datetime as dt
import json
import time
import urllib.error
import urllib.request
from pathlib import Path


def utc():
    return dt.datetime.now(dt.timezone.utc).strftime("%H:%M:%S")


def call(api, method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(api + path, data=data, method=method, headers={"Content-Type": "application/json"})
    started = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            status, payload = r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        status, payload = e.code, json.loads(e.read() or b"{}")
    return status, payload, (time.perf_counter() - started) * 1000


def order(i):
    return {"order_id": i, "customer_email": f"chaos{i}@mail.com", "customer_phone": "+380500000000", "region": "odesa",
            "items": [{"sku": "SKU-3", "name": "Monitor", "price": 4200, "quantity": 1}]}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--api", default="http://127.0.0.1:8080")
    p.add_argument("--fault", default="data/gateway.down")
    p.add_argument("--minutes", type=float, default=2)
    p.add_argument("--start", type=int, default=301, help="first order id (use a fresh range per run)")
    a = p.parse_args()
    fault = Path(a.fault)
    stats = {"total": 0, "5xx": 0}

    def log(method, path, body=None):
        status, payload, ms = call(a.api, method, path, body)
        stats["total"] += 1
        stats["5xx"] += status >= 500
        print(f"{utc()}Z {method:6} {path:32} -> {status} {ms:6.0f} ms {json.dumps(payload, ensure_ascii=False)[:110]}",
              flush=True)
        return status, payload

    print(f"{utc()}Z == baseline: gateway OK ==")
    base = [a.start, a.start + 1, a.start + 2]
    for i in base:
        log("POST", "/api/v1/orders", order(i))
    fault.parent.mkdir(exist_ok=True)
    fault.touch()
    print(f"{utc()}Z == FAULT INJECTED: {fault} (payment gateway unreachable) ==")
    end = time.time() + a.minutes * 60
    n = a.start + 3
    cancel_queue = list(base)
    while time.time() < end:
        log("GET", "/health")
        log("POST", "/api/v1/orders", order(n))
        n += 1
        if cancel_queue:
            oid = cancel_queue.pop(0)
            log("DELETE", f"/api/v1/orders/{oid}")
            log("DELETE", f"/api/v1/orders/{oid}")      # customer retries the cancel
    print(f"{utc()}Z == traffic stopped; total={stats['total']} 5xx={stats['5xx']} ==")


if __name__ == "__main__":
    main()
