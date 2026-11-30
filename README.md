# OSCAR home services scraper: Python API and CSV examples

Run **OSCAR Home Services Catalog Scraper (PT, ES, UK)** from Apify's web interface without writing code, or call the hosted Actor from Python, JavaScript or cURL to get structured home-services catalog rows.

This repository contains working request examples, sample input, sample output and CSV data so you can understand the result format before running a live request.

[Open OSCAR Home Services Catalog Scraper on Apify](https://apify.com/datascraperes/oscar-home-services-scraper?fpr=edudata)

## What this repository helps you do

- Collect the public OSCAR service catalog for a city, town or postal code in Portugal, Spain or the United Kingdom.
- Compare starting prices and option tiers for cleaning, repair, assembly, beauty, laundry, moving and other categories.
- Filter the catalog by category, service name and starting price before the per-locality cap.
- Export structured JSON or CSV rows for pricing research, market analysis or a local-service dataset.

## Example result

The repository includes a sanitized example in [`data/sample-output.json`](data/sample-output.json) and a tabular version in [`data/sample-output.csv`](data/sample-output.csv).

```json
{
  "recordType": "task",
  "recordId": "task:8abd7216-a0d1-4a87-a9b5-1caa6c0d58cc:91b66d8a-8e5b-4dfb-bebc-6bd04299328c",
  "category": "laundry",
  "task": {
    "titles": { "en": "Ironing (clothes)", "es": "Planchar (ropa)", "pt": "Engomar (roupa)" },
    "baseType": "iron_clothes"
  },
  "pricing": { "fromPrice": 19.8, "currency": "EUR" },
  "location": { "locality": "Lisboa", "area": "Lisboa", "countryCode": "PT", "currency": "EUR" }
}
```

Each Dataset row is one service in one resolved locality. Optional `faq` and `search` rows are added only when those inputs are enabled.

## Run without code

You can run the hosted Actor directly from the Apify web interface. This is the simplest option if you do not need to write a program.

1. Open [OSCAR Home Services Catalog Scraper on Apify](https://apify.com/datascraperes/oscar-home-services-scraper?fpr=edudata).
2. In the **Input** tab, enter one or more localities such as `Lisboa`, `Madrid`, `London`, `1000-001` or `SW1A 1AA`.
3. Optionally set categories, a service-name search, a price range and a per-locality cap, then click **Start**.
4. Open the **Dataset** tab to inspect the results.
5. Export the Dataset as JSON, CSV or Excel when you need a file for a spreadsheet or another tool.

Use [`docs/no-code-guide.md`](docs/no-code-guide.md) for the field-by-field walkthrough and [`data/sample-input.json`](data/sample-input.json) for a first test input.

## Try it with Apify's free plan

Apify's Free plan includes **$5 in monthly prepaid usage** that can be spent in the Apify Store or on your own Actors. No credit card is required to start. This can cover a small first test of **OSCAR Home Services Catalog Scraper (PT, ES, UK)** while you have credit available; it is not unlimited free usage.

Unused credits expire at the end of the billing cycle and do not roll over. Check the [current Apify pricing](https://apify.com/pricing?fpr=edudata) before running a larger batch.

## Quick start for developers

### Python

#### 1. Install the client

```bash
pip install -r examples/python/requirements.txt
```

#### 2. Set your Apify token

```bash
export APIFY_API_TOKEN="your-token"
```

On Windows PowerShell:

```powershell
$env:APIFY_API_TOKEN = "your-token"
```

#### 3. Run the example

```bash
python examples/python/run_oscar_catalog.py
```

The example reads [`data/sample-input.json`](data/sample-input.json), starts the hosted Actor and prints the returned dataset items.

## Input example

```json
{
  "localities": ["Lisboa"],
  "maxTasksPerLocality": 2
}
```

See the complete field guide in [`docs/input-reference.md`](docs/input-reference.md).

## Request examples

### cURL

See [`examples/curl-request.md`](examples/curl-request.md) for the synchronous API request.

### Python

- [`examples/python/run_oscar_catalog.py`](examples/python/run_oscar_catalog.py) — a single small run.
- [`examples/python/batch_localities.py`](examples/python/batch_localities.py) — several localities and filters in one run.
- [`examples/python/export_catalog_csv.py`](examples/python/export_catalog_csv.py) — export an existing run to CSV.

### JavaScript

See [`examples/javascript/request.mjs`](examples/javascript/request.mjs).

All examples use the hosted Apify Actor. They do not expose a proxy, bypass access controls or require the Actor source code locally.

## Output fields

The most useful fields are:

| Field | Meaning |
| --- | --- |
| `recordType` | `task` for a service row, `faq` for help content, `search` for suggestion data. |
| `category` | Source category such as `cleaning`, `repair` or `laundry`. |
| `task.titles.en` / `es` / `pt` | Localized service title. |
| `pricing.fromPrice` | Starting price in the location currency. |
| `pricing.hasOptions` / `optionCount` | Whether the service has option tiers and how many. |
| `location.locality` / `area` | Resolved city and OSCAR service area. |
| `location.countryCode` / `currency` | `PT`, `ES` or `GB` and the local currency. |
| `options` | Option tiers with price and duration, unless omitted by `includeTaskOptions`. |
| `content` | Included, not-included and ideal-for lists plus service notes. |
| `media` | Photos, thumbnails and category icon. |
| `source.taskPageUrl` | Public OSCAR service page when the area and base type are known. |

See [`docs/output-reference.md`](docs/output-reference.md) for the complete output contract.

## Common use cases

Read [`docs/use-cases.md`](docs/use-cases.md) for complete examples covering:

- Comparing service prices across Lisboa, Madrid and London.
- Tracking a specific service such as fridge repair or sofa cleaning.
- Exporting a full city catalog to CSV.
- Resolving a postal code instead of a city name.

## How to export OSCAR service prices to CSV

Run the Actor with the localities and filters you need, then set `APIFY_RUN_ID` and run [`examples/python/export_catalog_csv.py`](examples/python/export_catalog_csv.py). The script paginates the Dataset and writes the fields shown in [`data/sample-output.csv`](data/sample-output.csv). You can also use the Dataset **Export** button in the Apify console.

## How to scrape OSCAR by city or postal code

Put the city, town or postal code in `localities`. Examples: `Lisboa`, `Madrid`, `London`, `1000-001`, `28001`, `SW1A 1AA` or `10 Downing Street, London SW1A 2AA`. No coordinates are needed. Add `country` (`PT`, `ES` or `GB`) only when a name is ambiguous.

## FAQ

See [`docs/faq.md`](docs/faq.md) for questions derived from the actual Actor behavior.

## Limits and pricing

- Up to 20 localities per run.
- `maxTasksPerLocality` accepts 0 for all matching services or a number up to 500.
- Up to 10 optional `searchQueries`.
- Coverage is the public OSCAR catalog for Portugal, Spain and the United Kingdom.
- The Actor returns catalog data, not bookings, payments, worker profiles or live availability.
- Billing is pay per event: one charge per unique `task` row delivered. FAQ rows, suggestion rows, duplicates and failed requests are not charged. The FREE tier is **$0.001 per service row** ($1.00 per 1,000 rows), with lower tier prices at higher volume.

OSCAR Home Services Catalog Scraper (PT, ES, UK) is billed according to the public pricing shown on [Apify](https://apify.com/datascraperes/oscar-home-services-scraper?fpr=edudata).

## Hosted version

Use the hosted version when you need repeatable execution, batching, scheduling, API access or output storage without managing the scraping infrastructure yourself. It can be run from the web interface or called programmatically:

[Open OSCAR Home Services Catalog Scraper on Apify](https://apify.com/datascraperes/oscar-home-services-scraper?fpr=edudata)

## Responsible use

Use the returned data lawfully and respect the terms, access rules and privacy obligations that apply to your use case. Never commit API tokens or other credentials to this repository.

## Support

For a problem with the examples, [open a GitHub issue](https://github.com/datacrawler-edu/oscar-home-services-scraper-python/issues) with the command, sanitized input and error message. For an execution problem, include the Apify run ID but never include your token.

## License

This repository is released under the MIT License.
