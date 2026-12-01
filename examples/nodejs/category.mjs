// Browse a category node with the ScrapeBadger Amazon Scraper API.
//
// Run:  SCRAPEBADGER_API_KEY=your_key node examples/nodejs/category.mjs  (Node.js 18+)
// Docs: https://docs.scrapebadger.com/api-reference/endpoint/amazon/browse-category

const params = new URLSearchParams({
  node: '172282',
  domain: 'com',
});

const response = await fetch(`https://scrapebadger.com/v1/amazon/category?${params}`, {
  headers: { 'X-API-Key': process.env.SCRAPEBADGER_API_KEY },
  signal: AbortSignal.timeout(120000),
});
if (!response.ok) {
  throw new Error(`HTTP ${response.status}: ${await response.text()}`);
}
console.log(JSON.stringify(await response.json(), null, 2));
