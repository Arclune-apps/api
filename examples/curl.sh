#!/bin/sh
# Calls every public route once. Usage: sh examples/curl.sh [TICKER]
BASE="https://arclune-apps.vercel.app"
T="${1:-TSLA}"

echo "== prices";  curl -s "$BASE/api/prices"
echo; echo "== quote $T";  curl -s "$BASE/api/quote/$T"
echo; echo "== candles $T (1D)"; curl -s "$BASE/api/candles/$T?interval=1D" | head -c 300; echo " ..."
echo "== block";   curl -s "$BASE/api/block"
echo; echo "== health";  curl -s -w "\nstatus %{http_code}\n" "$BASE/api/health"
