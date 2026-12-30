# Lazada Scraper API

Scrape Lazada with a JSON API. This repo has working Python examples for DataGuru's Lazada scraper APIs: Lazada Product Details and Lazada Product Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0059 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Lazada APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Lazada Product Details](#lazada-product-details) | Get product details from a Lazada product URL, including price, discount, ratings, purchase options, specifications, images, seller and delivery information. | $0.0059 | [https://dataguru.cc/apis/lazada-product-details/](https://dataguru.cc/apis/lazada-product-details/) |
| [Lazada Product Search](#lazada-product-search) | Search Lazada in Singapore, Malaysia, the Philippines, Thailand, Vietnam or Indonesia by keyword and get matching products with titles, prices, discounts, ratings, units sold, images and sellers. | $0.012 | [https://dataguru.cc/apis/lazada-product-search/](https://dataguru.cc/apis/lazada-product-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/lazada-scraper-api.git
cd lazada-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py lazada-product-details
```

## Examples

Every example covers all 2 Lazada APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O lazada.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Lazada Product Details

Get product details from a Lazada product URL, including price, discount, ratings, purchase options, specifications, images, seller and delivery information.

- Endpoint: `POST https://api.dataguru.cc/api/v1/lazada/products/details`
- Price: $0.0059 per successful request ($5.90 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/lazada-product-details/
- Documentation: https://dataguru.cc/documentation/lazada-product-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `product_url` | string | yes | Full Lazada product URL from any Lazada country site (e.g. https://www.lazada.sg/products/pdp-i3325102351.html). |

**Response fields:** `product_id`, `sku_id`, `title`, `url`, `brand`, `price`, `in_stock`, `rating`, `sold`, `images`, `options`, `variants`, `highlights`, `description`, `specifications`, `box_contents`, `categories`, `seller`, `ships_from`, `delivery`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/lazada/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.lazada.sg/products/pdp-i3302822313.html"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "product_id": "3474455104",
  "sku_id": "125037587415",
  "title": "[New Launch] Xiaomi Smart Band 11 & 10 | 1.72\" AMOLED, 21-Day Battery, 150+ Sports Modes, Heart Rate & Sleep Tracking, 5ATM",
  "url": "https://www.lazada.sg/products/pdp-i3474455104.html",
  "brand": "Xiaomi",
  "price": {
    "current_price": 75.9,
    "original_price": 119,
    "formatted_price": "$75.90",
    "formatted_original_price": null,
    "discount": "36% Off",
    "currency": "SGD"
  },
  "in_stock": true,
  "rating": {
    "average_rating": 4.98,
    "review_count": 190,
    "star_counts": []
  },
  "sold": "748 sold",
  "images": [
    "https://sg-live-01.slatic.net/p/40bdfea48a0b03173c08601e882f0db6.jpg"
  ],
  "options": {},
  "variants": [],
  "highlights": [],
  "description": null,
  "specifications": {},
  "box_contents": null,
  "categories": [],
  "seller": {
    "name": "Xiaomi Official Store",
    "id": "1493712082",
    "url": null,
    "positive_rating": null,
    "highlights": []
  },
  "ships_from": "Singapore",
  "delivery": {
    "option": null,
    "estimate": null
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Lazada Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Lazada Product Search

Search Lazada in Singapore, Malaysia, the Philippines, Thailand, Vietnam or Indonesia by keyword and get matching products with titles, prices, discounts, ratings, units sold, images and sellers.

- Endpoint: `POST https://api.dataguru.cc/api/v1/lazada/products/search`
- Price: $0.012 per successful request ($12.00 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/lazada-product-search/
- Documentation: https://dataguru.cc/documentation/lazada-product-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return (up to 40). Default: `24`. |
| `location` | string | no | Two-letter code of the Lazada country site to search (SG, MY, PH, TH, VN or ID; default SG). Prices are in that country's currency. Allowed: `SG`, `MY`, `PH`, `TH`, `VN`, `ID`. |
| `query` | string | yes | Search keywords, e.g. "xiaomi band" |

**Response fields:** `query`, `location`, `total_results`, `returned_results`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/lazada/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "xiaomi band"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "xiaomi band",
  "location": "SG",
  "total_results": 4080,
  "returned_results": 24,
  "results": [
    {
      "product_id": "3474455104",
      "sku_id": "125037587415",
      "title": "[New Launch] Xiaomi Smart Band 11 & 10 | 1.72\" AMOLED, 21-Day Battery, 150+ Sports Modes, Heart Rate & Sleep Tracking, 5ATM",
      "url": "https://www.lazada.sg/products/pdp-i3474455104.html",
      "brand": "Xiaomi",
      "price": {
        "current_price": 75.9,
        "original_price": 119,
        "formatted_price": "$75.90",
        "formatted_original_price": null,
        "discount": "36% Off",
        "currency": "SGD"
      },
      "rating": 4.98,
      "review_count": 190,
      "sold": "748 sold",
      "image": "https://sg-live-01.slatic.net/p/40bdfea48a0b03173c08601e882f0db6.jpg",
      "seller": {
        "name": "Xiaomi Official Store",
        "id": "1493712082"
      },
      "ships_from": "Singapore",
      "in_stock": true,
      "sponsored": false
    },
    {
      "product_id": "3302822313",
      "sku_id": "22169359400",
      "title": "【NEW LAUNCH】Xiaomi Smart Band 11 Active/ 9 Active | 1.47\" 60Hz colour display, Supports 50 sports modes, Health monitoring, 5ATM water resistant",
      "url": "https://www.lazada.sg/products/pdp-i3302822313.html",
      "brand": "Xiaomi",
      "price": {
        "current_price": 29.9,
        "original_price": 53.9,
        "formatted_price": "$29.90",
        "formatted_original_price": null,
        "discount": "45% Off",
        "currency": "SGD"
      },
      "rating": 4.95,
      "review_count": 592,
      "sold": "3.3K sold",
      "image": "https://sg-live-01.slatic.net/p/9013da79bb85dda72b31c5bacd8e3f76.jpg",
      "seller": {
        "name": "Xiaomi Official Store",
        "id": "1493712082"
      },
      "ships_from": "Singapore",
      "in_stock": true,
      "sponsored": false
    },
    {
      "product_id": "13693524877",
      "sku_id": "124575941283",
      "title": "Xiaomi Smart Band 10",
      "url": "https://www.lazada.sg/products/pdp-i13693524877.html",
      "brand": "Xiaomi",
      "price": {
        "current_price": 74.9,
        "original_price": 156,
        "formatted_price": "$74.90",
        "formatted_original_price": null,
        "discount": "52% Off",
        "currency": "SGD"
      },
      "rating": 5,
      "review_count": 11,
      "sold": "50 sold",
      "image": "https://sg-live-01.slatic.net/p/318361eaa0fabfe9efc2fcdc801466d9.jpg",
      "seller": {
        "name": "Xiaomi SG WNP Authorised Store",
        "id": "1789888050"
      },
      "ships_from": "Singapore",
      "in_stock": true,
      "sponsored": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Lazada Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
