"""Smoke test of the order module: runs 6 business scenarios and shows which ones are broken.

Usage:  python tools/smoke_test.py
"""
import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

GREEN, RED, RESET = "\033[1;32m", "\033[1;31m", "\033[0m"


def make_order(order_id):
    from app.dto import CartItem, Order, Product
    order = Order(order_id, f"client{order_id}@mail.com", "+380000000000", "lviv", discount_code="WELCOME10")
    order.items.append(CartItem(Product("SKU-1", "Keyboard", 900.0), 1))
    order.items.append(CartItem(Product("SKU-2", "Mouse", 350.0), 2))
    return order


def main():
    from app import api
    scenarios = [
        ("1. quote (order total)", lambda: api.quote(make_order(1))),
        ("2. quote in USD", lambda: api.quote_in(make_order(2), "USD")),
        ("3. place order + payment", lambda: api.place(make_order(3))),
        ("4. invoice", lambda: (api.place(make_order(4)), api.invoice(4))[1]),
        ("5. cancel + refund", lambda: (api.place(make_order(5)), api.cancel(5))[1]),
        ("6. reminder e-mail", lambda: (api.place(make_order(6)), api.remind(6))[1]),
    ]
    failed = 0
    for name, run in scenarios:
        try:
            result = run()
            short = str(result).splitlines()[0][:60]
            print(f"{GREEN}PASS{RESET}  {name:28} -> {short}")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            frame = traceback.extract_tb(exc.__traceback__)[-1]
            where = f"{Path(frame.filename).as_posix().split('lab8_shop/')[-1]}:{frame.lineno}"
            print(f"{RED}FAIL{RESET}  {name:28} -> {type(exc).__name__}: {exc}  [at {where}]")
    total = len(scenarios)
    if failed:
        print(f"{RED}RESULT: {failed} of {total} scenarios are BROKEN{RESET}")
        sys.exit(1)
    print(f"{GREEN}RESULT: all {total} scenarios PASS{RESET}")


if __name__ == "__main__":
    main()
