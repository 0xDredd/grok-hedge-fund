import time, requests
from . import INFO

def info(body, retries=3):
    """POST to the public Hyperliquid info endpoint. Read-only, no auth."""
    for i in range(retries):
        r = requests.post(INFO, json=body, timeout=15)
        if r.status_code == 429:
            time.sleep(1 + i)
            continue
        r.raise_for_status()
        return r.json()
    r.raise_for_status()

def candles(coin, interval="15m", hours=48):
    end = int(time.time() * 1000)
    return info({"type": "candleSnapshot", "req": {"coin": coin, "interval": interval,
                 "startTime": end - hours * 3600_000, "endTime": end}})

def closes_1m(coin, hours=48):
    """1-minute closes for the last `hours` (max ~83h per call: 5000 candles)."""
    cs = candles(coin, "1m", hours)
    return [(int(c["t"]), float(c["c"])) for c in cs]
