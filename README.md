# TradeIndia Scraper & API - Indian Suppliers, Prices, MOQ

**TradeIndia scraper** for sourcing teams and B2B lead generation: enter a product keyword such as `led lights` and get TradeIndia's suppliers as clean JSON, CSV or Excel. Each row is one listing with the **supplier name, company URL, city and state, business type, year established and years in business, TrustStamp badge**, plus the product, **price range, MOQ**, full specifications and trade terms (payment terms, supply ability, delivery time, export markets, certifications). Use it as a **TradeIndia supplier scraper**, an **Indian manufacturer directory export**, or an unofficial **TradeIndia API** from your own code, Make, Zapier or n8n.

It reads the data TradeIndia's own pages carry, over plain HTTP, with **no browser and no login**. 100 listings took 14 seconds in a cloud run on 28 Oct 2026 (256 MB, start-up included); 120 took 3.5 seconds in a local test.

> **Store page:** [TradeIndia Scraper & API - Indian Suppliers, Prices, MOQ](https://apify.com/rel8ble/tradeindia-scraper) on Apify. I built and maintain this actor; it is a paid tool that runs on your own Apify account (Apify's free plan includes monthly credit). This repo holds free, copy-paste examples for calling it from Python and Node.

## What it extracts

- **Supplier**: company name, TradeIndia profile URL, supplier ID, city, state, country (ISO code), business types (Manufacturer, Exporter, Supplier, Trading Company, Distributor), what it deals in.
- **Trust signals**: **TrustStamp** verified badge and its verification page, premium / super / star seller badges, paid-member flag, **year established and years in business**, years on TradeIndia, WhatsApp enquiries on or off.
- **Product**: name and full title, product URL, image, category, keywords, description, in-stock flag.
- **Price and MOQ**: price as shown, `priceMin` / `priceMax` as numbers, currency (INR or USD), price unit, **minimum order quantity** as a number with its unit.
- **Specifications**: every attribute the supplier filled in, as `{ label: value }` (material, wattage, size, color, ...).
- **Trade terms**: payment terms (L/C, T/T, CAD, ...), supply ability, delivery time, sample availability and policy, packaging, FOB port, main export markets, main domestic market, certifications (ISO, CE, ...).
- **More from the supplier**: up to 10 of its other products with price and URL.
- **More suppliers per keyword**: after the all-India category page, the actor reads the same category for TradeIndia's top 20 cities (Delhi, Mumbai, Ahmedabad, ...), so one keyword gives several hundred unique listings.

## Sample output

Real rows from `sample-output.json` (a cloud run of the actor), trimmed to a few columns. The full rows are in [`sample-output.json`](sample-output.json).

| productName | productTitle | priceText | priceMin | priceMax | priceUnit |
|---|---|---|---|---|---|
| LED Flood Light 50 W | LED Flood Light - 50W / IP66 Rated, 402x... | 8-38 USD ($) | 8 | 38 | Piece/Pieces |
| Rechargeable LED Tube Light | LED Rechargeable Tube Light - Metal Body... | 450 INR | 450 | 450 | Piece/Pieces |
| LED Bulb 9 W | White Led Bulb 9 W | 1 USD ($) | 1 | 1 | Unit/Units |
| 5mm LED Series Light | 5Mm Led Series Light - Color: Multi Colour | 75.0 INR | 75 | 75 | Piece/Pieces |
| LED Lighting | LED Lighting | 3150 INR | 3150 | 3150 | Bundle |

## Run it

Get an API token at [console.apify.com/settings/integrations](https://console.apify.com/settings/integrations) and replace `<YOUR_APIFY_TOKEN>` (or set `APIFY_TOKEN`). Both scripts are in [`examples/`](examples/).

### Python

```bash
pip install apify-client
python examples/run.py
```

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("rel8ble/tradeindia-scraper").call(run_input={
    "searchTerms": [
        "led lights",
        "solar street light"
    ],
    "maxResultsPerSearch": 300,
    "uniqueSuppliers": True,
    "verifiedOnly": True,
    "manufacturersOnly": True
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js

```bash
npm install apify-client
node examples/run.mjs
```

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });
const run = await client.actor('rel8ble/tradeindia-scraper').call({
    "searchTerms": [
        "led lights",
        "solar street light"
    ],
    "maxResultsPerSearch": 300,
    "uniqueSuppliers": true,
    "verifiedOnly": true,
    "manufacturersOnly": true
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

### One HTTP call (curl)

```bash
curl -X POST "https://api.apify.com/v2/acts/rel8ble~tradeindia-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"searchTerms":["led lights","solar street light"],"maxResultsPerSearch":300,"uniqueSuppliers":true,"verifiedOnly":true,"manufacturersOnly":true}'
```

All input fields are documented on the [Store page](https://apify.com/rel8ble/tradeindia-scraper) (Input tab). It also runs from the Apify console with no code, on a schedule, and from Make, Zapier, n8n or an AI agent via the [Apify MCP server](https://mcp.apify.com?tools=rel8ble/tradeindia-scraper).

## Pricing

**$0.70 per 1,000 results** (pay per result). Filtered rows, duplicates and failed requests are never charged, and there is no start fee. Apify platform usage and proxies are included: the price above is all you pay.

## Use cases

- **Sourcing from India**: shortlist manufacturers for a product with price, MOQ, delivery time and export markets side by side.
- **B2B lead generation**: turn on **One row per supplier** for a clean list of Indian manufacturers, exporters and distributors per product and city.
- **Price research**: compare unit prices and MOQs across hundreds of Indian suppliers.
- **Supplier vetting**: filter to TrustStamp-verified manufacturers with 10+ years in business.
- **Market maps**: count suppliers per city and state for a category.
- **Scheduled monitoring**: run the same keywords weekly on an Apify schedule and diff on `productId` / `supplierId` to catch new suppliers and price or MOQ changes.
- **Compare marketplaces**: run the same keyword on our IndiaMART, Alibaba, Global Sources and DHgate scrapers (same account) and compare prices and MOQs.
- **AI sourcing agents**: let an agent pull a supplier shortlist through the Apify MCP server.

## FAQ

### Does it give phone numbers or e-mails?

No. TradeIndia only shows phone numbers to signed-in members, and this actor never logs in. You get the company profile URL, city, state and WhatsApp-enquiry flag; for direct contacts, feed the supplier names into our IndiaMART scraper (public business phone numbers) or the Website Contact Scraper.

### How many results can I get per keyword?

TradeIndia shows about 28 listings per page without a login. The actor reads the all-India category page and then the same category for up to 20 top cities, so a broad keyword gives roughly 300-550 unique listings. Add more keywords for more.

### Are there quantity price tiers?

TradeIndia lists a price or a price range per unit plus an MOQ, not a full quantity ladder, so you get `priceMin`, `priceMax` and `moq`.

### Is it legal to scrape TradeIndia?

It collects only public business and product data shown to every visitor, from pages TradeIndia's robots.txt allows (it never requests search or "page 2" URLs that robots.txt excludes), with no login. You are responsible for using the data in line with TradeIndia's terms and laws such as India's DPDP Act and GDPR. This is not legal advice.

### Can I schedule it or call it through an API?

Yes. Run it on an Apify schedule, through the Apify REST API, the JavaScript / Python clients, Make, Zapier, n8n, or from AI agents via the Apify MCP server. Join runs on `productId` or `supplierId` to track changes.

### Is there an official TradeIndia API?

Not for searching. TradeIndia's API access is for its paid sellers, to pull their own buyer enquiries into a CRM. There is no public API that lists suppliers or products by keyword, so this actor reads the public category pages.

## More scrapers

This is one of 150+ scrapers in the [rel8ble catalog](https://github.com/Rel8ble/rel8ble-scrapers-mcp) (leads, trade-fair exhibitors, company registers, B2B suppliers, e-commerce, jobs, real estate). All of them: [apify.com/rel8ble](https://apify.com/rel8ble).

## License

The example code in this repo is MIT licensed. The actor itself is a hosted Apify service, used under Apify's terms.
