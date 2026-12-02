// Get product reviews with the ScrapeBadger Amazon Scraper API.
//
// Public reviews are the ones Amazon shows to signed-out visitors. Some marketplaces,
// amazon.com among them, currently show none; there the call answers 422 and isn't
// billed.
//
// Run:  SCRAPEBADGER_API_KEY=your_key node examples/nodejs/reviews.mjs  (Node.js 18+)
// Docs: https://docs.scrapebadger.com/api-reference/endpoint/amazon/get-reviews

const asin = 'B0CHX1W1XY';
const params = new URLSearchParams({
  domain: 'de',
});

const response = await fetch(`https://scrapebadger.com/v1/amazon/products/${encodeURIComponent(asin)}/reviews?${params}`, {
  headers: { 'X-API-Key': process.env.SCRAPEBADGER_API_KEY },
  signal: AbortSignal.timeout(120000),
});
if (!response.ok) {
  throw new Error(`HTTP ${response.status}: ${await response.text()}`);
}
console.log(JSON.stringify(await response.json(), null, 2));
