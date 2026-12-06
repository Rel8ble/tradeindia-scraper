"""Run the TradeIndia Scraper & API on Apify and save the rows to tradeindia-scraper.json / .csv.

pip install apify-client
Set APIFY_TOKEN in your environment (Apify console > Settings > Integrations).
"""
import csv
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ.get("APIFY_TOKEN", "<YOUR_APIFY_TOKEN>"))

run_input = {
    "searchTerms": [
        "led lights",
        "solar street light"
    ],
    "maxResultsPerSearch": 300,
    "uniqueSuppliers": True,
    "verifiedOnly": True,
    "manufacturersOnly": True
}

run = client.actor("rel8ble/tradeindia-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"{len(items)} rows")

with open("tradeindia-scraper.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)

if items:
    fields = sorted({k for row in items for k, v in row.items() if not isinstance(v, (dict, list))})
    with open("tradeindia-scraper.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(items)

for row in items[:5]:
    print(row.get("searchTerm"), row.get("position"), row.get("listingType"))
