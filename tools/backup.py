"""Backup / restore / restore-drill of the order store (see ISD, backup policy).

Usage:
  python tools/backup.py backup  --data data/orders.json --dest backups/
  python tools/backup.py restore --archive backups/orders-<ts>.json.gz --data data/orders.json
  python tools/backup.py drill   --data data/orders.json --dest backups/
"""
import argparse
import datetime as dt
import gzip
import hashlib
import json
import shutil
import sys
import tempfile
import time
from pathlib import Path


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def backup(data, dest):
    dest = Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    archive = dest / f"orders-{stamp}.json.gz"
    with open(data, "rb") as src, gzip.open(archive, "wb") as dst:
        shutil.copyfileobj(src, dst)
    (archive.with_suffix(".sha256")).write_text(sha256(data), encoding="utf-8")
    print(f"[backup] {data} -> {archive}  sha256={sha256(data)[:16]}...")
    return archive


def restore(archive, data):
    with gzip.open(archive, "rb") as src, open(data, "wb") as dst:
        shutil.copyfileobj(src, dst)
    expected = Path(archive).with_suffix(".sha256").read_text(encoding="utf-8").strip()
    ok = sha256(data) == expected
    print(f"[restore] {archive} -> {data}  checksum {'OK' if ok else 'MISMATCH'}")
    return ok


def drill(data, dest):
    started = time.perf_counter()
    print(f"[drill] start {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M:%S} UTC")
    original = json.loads(Path(data).read_text(encoding="utf-8"))
    archive = backup(data, dest)
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "orders.json"          # restore into an ISOLATED place, never over prod
        ok = restore(archive, target)
        restored = json.loads(target.read_text(encoding="utf-8"))
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
        from app.services.repository import OrderRepository
        repo = OrderRepository(target)              # the application can really read the copy
        same = restored == original and len(repo.orders) == len(original["orders"])
    took = time.perf_counter() - started
    print(f"[drill] orders in source={len(original['orders'])} restored={len(repo.orders)} identical={same}")
    print(f"[drill] restore time {took:.2f}s (RTO target 30 min)  -> {'PASS' if ok and same else 'FAIL'}")
    return ok and same


def main():
    p = argparse.ArgumentParser()
    p.add_argument("cmd", choices=["backup", "restore", "drill"])
    p.add_argument("--data", default="data/orders.json")
    p.add_argument("--dest", default="backups")
    p.add_argument("--archive")
    a = p.parse_args()
    if a.cmd == "backup":
        backup(a.data, a.dest)
    elif a.cmd == "restore":
        sys.exit(0 if restore(a.archive, a.data) else 1)
    else:
        sys.exit(0 if drill(a.data, a.dest) else 1)


if __name__ == "__main__":
    main()
