# Arclune API

The public read API of [Arclune](https://arclune-apps.vercel.app) at **`https://arclune-apps.vercel.app/api`**: live
prices of the tokenized assets, one quote, candles, the latest Robinhood Chain block and a health report.

Every route is a `GET`, needs no key and answers JSON. A bad request answers `{ "error": "bad request" }` with 400, and a
source that cannot be reached answers `{ "error": "unavailable" }` with 502. Asset tickers are not case sensitive.

## Examples (no dependencies)

```bash
sh examples/curl.sh TSLA          # curl: every route once
node examples/prices.mjs NVDA     # Node 18+: live prices as plain lines
python3 examples/candles.py TSLA 1D   # Python 3.8+: the last five candles
```

```
TSLA       393.61 USD
NVDA       142.04 USD
as of 2026-12-20T13:35:50.680Z
```

The base URL is one constant at the top of each example.

## Routes

| Route | Returns | Cache |
| :--- | :--- | :--- |
| `GET /api/prices` | The live price of every asset and of ETH | 3 s |
| `GET /api/quote/:ticker` | One asset: price, daily high and low, halt flag, time | 2 s |
| `GET /api/candles/:ticker?interval=…` | OHLCV candles for one asset | 5 s |
| `GET /api/block` | The latest Robinhood Chain mainnet block | 5 s |
| `GET /api/health` | Chain head, price age and how far the Launchpad token list lags | none |

The cache is on the CDN (`Cache-Control: public, s-maxage=…`), so many clients share one request.

### Prices

`GET /api/prices` answers:

```json
{
  "prices": {
    "TSLA": { "price": 393.61, "halted": false },
    "ETH": { "price": 1569.24, "halted": false }
  },
  "at": 1797773730750
}
```

`price` is the middle of the token bid and ask in USD. `at` is the server time in milliseconds. An asset whose price could
not be read is left out. 502 when no price could be read at all.

### Quote

`GET /api/quote/TSLA` answers:

```json
{ "price": 393.61, "high": 394.29, "low": 372.62, "halted": false, "at": "2026-12-20T13:35:32.661267833Z" }
```

When the bid and ask are more than 2% apart (outside market hours) there is no quote and the route answers 502. An unknown
ticker answers 400.

### Candles

`GET /api/candles/TSLA?interval=1D` answers `{ "candles": [ … ] }` with one object per candle, oldest first:

```json
{ "time": 1758672000, "open": 429.81, "high": 444.21, "low": 429.04, "close": 442.77, "volume": 0 }
```

`time` is the start of the candle in unix seconds. Prices follow the Arcus oracle feed, not onchain trades, so `volume` can be 0.

| `interval` | Candle | Count |
| :--- | :--- | ---: |
| `1m` | 1 minute | 480 |
| `5m` (default) | 5 minutes | 600 |
| `15m` | 15 minutes | 600 |
| `1h` | 1 hour | 720 |
| `1D` | 1 day | 365 |
| `1W` | 1 week | 260 |

An unknown ticker or interval answers 400.

### Block

`GET /api/block` answers:

```json
{ "block": "142628681", "chainId": 4663, "at": 1797773730750 }
```

`block` is a string because block numbers can pass the safe integer range of JSON numbers. 502 with `{ "error": "…" }` when the
RPC cannot be reached.

### Health

`GET /api/health` answers:

```json
{ "head": 142628746, "dataBlock": 142628712, "dataAgeSec": 1, "lag": 34, "launchpadTokens": 4, "scanComplete": true, "maxLag": 3000, "maxAgeSec": 300, "ok": true }
```

| Field | Meaning |
| :--- | :--- |
| `head` | The latest block of Robinhood Chain |
| `dataBlock` | The block the Launchpad token list was read up to |
| `lag` | `head` minus `dataBlock`, in blocks |
| `dataAgeSec` | Age in seconds of the newest Stock Token price |
| `launchpadTokens` | Tokens in the Launchpad list |
| `scanComplete` | Whether the token scan finished |
| `ok` | `true` when `lag` is under `maxLag` (3000 blocks), the price is younger than `maxAgeSec` (300) and the scan finished |

The status is 200 when `ok` is `true` and 503 when not.

## Assets

`TSLA`, `NVDA`, `AAPL`, `MSFT`, `AMZN`, `GOOGL`, `META`, `AMD`, `COIN`, `PLTR`, `NFLX`, `PYPL`, `SPY`, `QQQ`, `VTI`,
`GLD`, `SLV`, `USO`, `SGOV`, `SHY`. Prices of Stock Tokens come from the Robinhood public API and ETH from public price feeds.

## Related

[docs](https://github.com/Arclune-apps/docs) (how Arclune works) · [interfaces](https://github.com/Arclune-apps/interfaces)
(the ABI and the contract addresses) · [verify](https://github.com/Arclune-apps/verify) (checks that an address is an
Arclune token from your machine)

## License

MIT
