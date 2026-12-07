"""Smoke test of the document classes: renders every document and shows which ones are broken.

Usage:  python tools/smoke_documents.py
"""
import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

GREEN, RED, RESET = "\033[1;32m", "\033[1;31m", "\033[0m"


def main():
    from app.documents import build_documents
    from app.dto import CartItem, Order, Product
    order = Order(7, "olena@mail.com", "+380000000000", "kyiv")
    order.items.append(CartItem(Product("SKU-1", "Keyboard", 900.0), 1))
    order.items.append(CartItem(Product("SKU-2", "Mouse", 350.0), 2))
    failed = 0
    docs = build_documents(order)
    for name, doc in docs.items():
        try:
            text = doc.render()
            print(f"{GREEN}PASS{RESET}  {name:20} -> {text.splitlines()[0]}")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            frame = traceback.extract_tb(exc.__traceback__)[-1]
            where = f"{Path(frame.filename).as_posix().split('lab8_shop/')[-1]}:{frame.lineno}"
            print(f"{RED}FAIL{RESET}  {name:20} -> {type(exc).__name__}: {exc}  [at {where}]")
    if failed:
        print(f"{RED}RESULT: {failed} of {len(docs)} documents are BROKEN{RESET}")
        sys.exit(1)
    print(f"{GREEN}RESULT: all {len(docs)} documents render correctly{RESET}")


if __name__ == "__main__":
    main()
