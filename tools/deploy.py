"""RB-001 automation (level 1 -- scripted): deploy a release tag of Lab Shop with health check and rollback.

Usage:
  python tools/deploy.py --tag v1.3.0                # deploy
  python tools/deploy.py --rollback                  # go back to the previous release
Steps: pre-deploy backup -> checkout tag -> smoke test -> restart API -> health check (5 tries) -> rollback on failure.
"""
import argparse
import datetime as dt
import json
import os
import signal
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(os.environ.get("DEPLOY_ROOT", Path(__file__).resolve().parent.parent))  # deployment checkout
TOOLS = Path(__file__).resolve().parent  # ops tools live outside the checkout on the host
STATE = ROOT / "data" / "deploy-state.json"
PIDFILE = ROOT / "data" / "api.pid"
DATA = ROOT / "data" / "orders.json"
HEALTH = os.environ.get("HEALTH_URL", "http://127.0.0.1:8000/health")


def log(msg):
    print(f"{dt.datetime.now(dt.timezone.utc):%H:%M:%S}Z  {msg}", flush=True)


def run(*cmd):
    log("$ " + " ".join(cmd))
    return subprocess.run(cmd, cwd=ROOT, check=True, capture_output=True, text=True).stdout.strip()


def stop_api():
    if PIDFILE.exists():
        pid = int(PIDFILE.read_text())
        try:
            os.kill(pid, signal.SIGTERM)
            log(f"stopped API pid={pid}")
        except OSError:
            pass
        PIDFILE.unlink()
        time.sleep(1)


def start_api():
    env = dict(os.environ, SHOP_DATA_FILE=str(DATA))
    out = open(ROOT / "data" / "api.log", "a", encoding="utf-8")
    proc = subprocess.Popen([sys.executable, "-m", "app.http_api"], cwd=ROOT, env=env, stdout=out, stderr=out)
    PIDFILE.write_text(str(proc.pid))
    log(f"started API pid={proc.pid}")


def healthy(tries=5):
    for i in range(1, tries + 1):
        try:
            with urllib.request.urlopen(HEALTH, timeout=2) as r:
                body = json.loads(r.read())
                log(f"health check {i}/{tries}: {r.status} {body}")
                if r.status == 200 and body.get("status") == "ok":
                    return True
        except Exception as exc:  # noqa: BLE001
            log(f"health check {i}/{tries}: FAIL {exc}")
        time.sleep(1)
    return False


def deploy(ref):
    STATE.parent.mkdir(exist_ok=True)
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    previous = state.get("current") or run("git", "rev-parse", "HEAD")
    if DATA.exists():
        log(run(sys.executable, str(TOOLS / "backup.py"), "backup", "--data", str(DATA), "--dest", "backups"))
    run("git", "checkout", "--quiet", ref)
    log("smoke: " + run(sys.executable, "tools/smoke_test.py").splitlines()[-1])
    stop_api()
    start_api()
    if healthy():
        STATE.write_text(json.dumps({"current": ref, "previous": previous}))
        log(f"DEPLOY OK: {ref} (previous {previous})")
        return 0
    log("DEPLOY FAILED -> automatic rollback")
    return rollback_to(previous)


def rollback_to(ref):
    run("git", "checkout", "--quiet", ref)
    stop_api()
    start_api()
    ok = healthy()
    if ok:
        STATE.write_text(json.dumps({"current": ref, "previous": ref}))
    log(f"ROLLBACK {'OK' if ok else 'FAILED -> escalate to L3 (see RB-001)'}: {ref}")
    return 0 if ok else 2


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--tag")
    p.add_argument("--rollback", action="store_true")
    a = p.parse_args()
    if a.rollback:
        state = json.loads(STATE.read_text())
        sys.exit(rollback_to(state["previous"]))
    sys.exit(deploy(a.tag))


if __name__ == "__main__":
    main()
