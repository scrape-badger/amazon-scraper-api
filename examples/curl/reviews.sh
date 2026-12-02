#!/usr/bin/env bash
# Get product reviews with the ScrapeBadger Amazon Scraper API.
# Public reviews are the ones Amazon shows to signed-out visitors. Some marketplaces,
# amazon.com among them, currently show none; there the call answers 422 and isn't
# billed.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/reviews.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/amazon/get-reviews

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/amazon/products/B0CHX1W1XY/reviews" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'domain=de'
