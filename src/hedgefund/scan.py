"""HUNTER: scan all 48 coins and rank them by how cleanly they echo BTC.

    python -m hedgefund.scan                # last 48h, top 10
    python -m hedgefund.scan --top 48
"""
import argparse, time
from . import COINS, LEADER
from .api import closes_1m
from .lag import align, lag_profile, best_echo

def scan(hours=48, max_lag=60, pause=0.25):
    lead = closes_1m(LEADER, hours)
    rows = []
    for c in COINS:
        try:
            a, b = align(lead, closes_1m(c, hours))
            L, r = best_echo(lag_profile(a, b, max_lag))
            rows.append((c, L, r))
        except Exception as e:  # coin missing or API hiccup: skip it
            print(f"skip {c}: {e}")
        time.sleep(pause)
    return sorted(rows, key=lambda x: -x[2])

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=int, default=48)
    ap.add_argument("--top", type=int, default=10)
    a = ap.parse_args()
    for c, L, r in scan(a.hours)[: a.top]:
        print(f"{c:8s} echo {L:3d} min   rho {r:+.3f}")
