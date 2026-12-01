#!/usr/bin/env bash
# Get today's deals with the ScrapeBadger Amazon Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/deals.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/amazon/deals

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/amazon/deals" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'domain=com'
