"""SNIPER (paper): if BTC moved more than THRESH in the last WINDOW minutes,
print the direction the echo coin would be expected to follow in LAG minutes.
Prints an idea only. Never sends anything anywhere.

    python -m hedgefund.signal SOL --lag 38 --thresh 0.4
"""
import argparse
from . import LEADER
from .api import closes_1m

def idea(coin, lag, thresh=0.4, window=10):
    px = closes_1m(LEADER, 2)
    if len(px) < window + 1:
        return None
    move = (px[-1][1] / px[-1 - window][1] - 1) * 100
    if abs(move) < thresh:
        return {"coin": coin, "action": "WAIT", "btc_move_pct": round(move, 3)}
    return {"coin": coin, "action": "PAPER LONG" if move > 0 else "PAPER SHORT",
            "btc_move_pct": round(move, 3), "expected_echo_in_min": lag, "stop_pct": 0.3}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("coin")
    ap.add_argument("--lag", type=int, required=True)
    ap.add_argument("--thresh", type=float, default=0.4)
    ap.add_argument("--window", type=int, default=10)
    a = ap.parse_args()
    print(idea(a.coin, a.lag, a.thresh, a.window))
    print("Paper idea only. Not financial advice.")
