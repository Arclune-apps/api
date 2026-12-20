// Prints the live price of every asset. Node 18+: node examples/prices.mjs [TICKER ...]
const BASE = "https://arclune-apps.vercel.app";

const res = await fetch(`${BASE}/api/prices`);
if (!res.ok) {
  console.error(`prices: HTTP ${res.status}`);
  process.exit(1);
}
const { prices, at } = await res.json();
const wanted = process.argv.slice(2).map((t) => t.toUpperCase());
for (const [ticker, { price, halted }] of Object.entries(prices)) {
  if (wanted.length && !wanted.includes(ticker)) continue;
  console.log(`${ticker.padEnd(6)} ${price.toFixed(2).padStart(10)} USD${halted ? "  (trading halted)" : ""}`);
}
console.log(`as of ${new Date(at).toISOString()}`);
