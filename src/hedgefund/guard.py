"""GUARD: whale check. Looks for an outsized wall in the L2 book near the price.
A wall bigger than X times the average level within 0.3% means: SKIP.

    python -m hedgefund.guard SOL
"""
import argparse
from .api import info

def whale_wall(coin, band_pct=0.3, factor=8.0):
    book = info({"type": "l2Book", "coin": coin})
    bids, asks = book["levels"]
    mid = (float(bids[0]["px"]) + float(asks[0]["px"])) / 2
    lo, hi = mid * (1 - band_pct / 100), mid * (1 + band_pct / 100)
    near = [(float(l["px"]), float(l["sz"]) * float(l["px"]), side)
            for side, lv in (("bid", bids), ("ask", asks)) for l in lv if lo <= float(l["px"]) <= hi]
    if not near:
        return {"coin": coin, "verdict": "OK", "reason": "no levels in band"}
    avg = sum(n[1] for n in near) / len(near)
    big = max(near, key=lambda n: n[1])
    if big[1] > factor * avg:
        return {"coin": coin, "verdict": "SKIP", "reason": f"whale {big[2]} wall ${big[1]:,.0f} at {big[0]}"}
    return {"coin": coin, "verdict": "OK", "biggest_usd": round(big[1])}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("coin")
    print(whale_wall(ap.parse_args().coin))
