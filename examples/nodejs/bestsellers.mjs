// Get bestsellers by category with the ScrapeBadger Amazon Scraper API.
//
// Run:  SCRAPEBADGER_API_KEY=your_key node examples/nodejs/bestsellers.mjs  (Node.js 18+)
// Docs: https://docs.scrapebadger.com/api-reference/endpoint/amazon/bestsellers

const params = new URLSearchParams({
  domain: 'com',
  category: 'electronics',
});

const response = await fetch(`https://scrapebadger.com/v1/amazon/bestsellers?${params}`, {
  headers: { 'X-API-Key': process.env.SCRAPEBADGER_API_KEY },
  signal: AbortSignal.timeout(120000),
});
if (!response.ok) {
  throw new Error(`HTTP ${response.status}: ${await response.text()}`);
}
console.log(JSON.stringify(await response.json(), null, 2));
