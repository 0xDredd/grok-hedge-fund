"""MINER: does the echo hold day after day? Measures the best lag per 24h window.

    python -m hedgefund.history SOL --days 3
"""
import argparse
from . import LEADER
from .api import closes_1m
from .lag import align, lag_profile, best_echo

def windows(coin, days=3, max_lag=60):
    lead, other = align(closes_1m(LEADER, 24 * days), closes_1m(coin, 24 * days))
    out, step = [], 24 * 60
    for d in range(0, len(lead) - step + 1, step):
        out.append(best_echo(lag_profile(lead[d:d + step], other[d:d + step], max_lag)))
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("coin")
    ap.add_argument("--days", type=int, default=3)
    a = ap.parse_args()
    for i, (L, r) in enumerate(windows(a.coin, a.days)):
        print(f"day {i + 1}: echo {L:3d} min  rho {r:+.3f}")
    print("Note: the 1m candle API returns at most ~5000 candles (~3.5 days).")
