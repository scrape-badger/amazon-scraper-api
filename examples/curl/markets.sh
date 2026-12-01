#!/usr/bin/env bash
# List marketplaces with the ScrapeBadger Amazon Scraper API.
# Run:  SCRAPEBADGER_API_KEY=your_key bash examples/curl/markets.sh
# Docs: https://docs.scrapebadger.com/api-reference/endpoint/amazon/list-markets

curl -sS --max-time 120 -G "https://scrapebadger.com/v1/amazon/markets" \
  -H "X-API-Key: $SCRAPEBADGER_API_KEY"
