"""Prints the last candles of one asset. Python 3.8+: python3 examples/candles.py [TICKER] [INTERVAL]"""
import json
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

BASE = "https://arclune-apps.vercel.app"
ticker = (sys.argv[1] if len(sys.argv) > 1 else "TSLA").upper()
interval = sys.argv[2] if len(sys.argv) > 2 else "1D"

try:
    with urllib.request.urlopen(f"{BASE}/api/candles/{ticker}?interval={interval}", timeout=20) as r:
        candles = json.load(r)["candles"]
except urllib.error.HTTPError as e:
    sys.exit(f"candles: HTTP {e.code} {e.read().decode()}")

for c in candles[-5:]:
    t = datetime.fromtimestamp(c["time"], tz=timezone.utc).strftime("%Y-%m-%d %H:%M")
    print(f'{t}  open {c["open"]:.2f}  high {c["high"]:.2f}  low {c["low"]:.2f}  close {c["close"]:.2f}')
