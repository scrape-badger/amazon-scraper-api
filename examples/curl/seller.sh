#!/usr/bin/env bash
# Get a seller profile with the ScrapeBadger Amazon Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/seller.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/amazon/get-seller

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/amazon/sellers/ALAQLAKJ574UN" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY" \
  --data-urlencode 'domain=com'
