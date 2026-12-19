"""ORACLE: how many minutes does a coin lag behind BTC?

Cross-correlation of 1-minute returns: corr(BTC return at t, coin return at t+L)
for L = 0..max_lag minutes. The lag with the highest correlation is the "echo".

    python -m hedgefund.lag SOL            # last 48h, lags 0..60 min
    python -m hedgefund.lag SOL --hours 72 --max-lag 90
"""
import argparse
import numpy as np
from . import LEADER
from .api import closes_1m

def align(a, b):
    """Keep only minutes present in both series."""
    da, db = dict(a), dict(b)
    ts = sorted(set(da) & set(db))
    return np.array([da[t] for t in ts]), np.array([db[t] for t in ts])

def returns(p):
    return np.diff(np.log(p))

def lag_profile(leader_px, coin_px, max_lag=60):
    """Return list of (lag_minutes, correlation)."""
    rl, rc = returns(leader_px), returns(coin_px)
    out = []
    for L in range(0, max_lag + 1):
        x = rl[: len(rl) - L] if L else rl
        y = rc[L:]
        n = min(len(x), len(y))
        if n < 30:
            break
        x, y = x[:n], y[:n]
        if x.std() == 0 or y.std() == 0:
            out.append((L, 0.0))
            continue
        out.append((L, float(np.corrcoef(x, y)[0, 1])))
    return out

def best_echo(profile, min_lag=1):
    """Strongest correlation at lag >= min_lag (lag 0 is just 'moves together')."""
    cand = [p for p in profile if p[0] >= min_lag]
    return max(cand, key=lambda p: p[1]) if cand else (0, 0.0)

def measure(coin, hours=48, max_lag=60):
    lead, other = align(closes_1m(LEADER, hours), closes_1m(coin, hours))
    prof = lag_profile(lead, other, max_lag)
    return prof, best_echo(prof)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("coin")
    ap.add_argument("--hours", type=int, default=48)
    ap.add_argument("--max-lag", type=int, default=60)
    a = ap.parse_args()
    prof, (L, r) = measure(a.coin, a.hours, a.max_lag)
    for lag, c in prof:
        bar = "#" * int(max(0, c) * 60)
        print(f"{lag:3d}m  {c:+.3f}  {bar}")
    print(f"\nstrongest echo of {LEADER} in {a.coin}: {L} min  (rho {r:+.3f})")
    print("Read-only measurement. A past echo is not a promise of a future one.")
