# FAQ

## Can I run this Actor without Python or code?

Yes. Open the [hosted Actor](https://apify.com/datascraperes/oscar-home-services-scraper?fpr=edudata), enter the localities in the **Input** tab, click **Start** and inspect or export the results from **Dataset**. See [`docs/no-code-guide.md`](no-code-guide.md).

## Can I test this Actor with Apify's free plan?

Apify's Free plan currently includes **$5 in monthly prepaid usage** for the Apify Store or your own Actors. It can cover a small test while credit is available, but it is not unlimited free usage. Unused credit expires at the end of the billing cycle. Check the [current Apify pricing](https://apify.com/pricing?fpr=edudata) for the current terms.

## Do I need coordinates?

No. Enter a city, town, postal code or short address in `localities`. The hosted Actor resolves the location to coordinates internally. Supported countries are Portugal, Spain and the United Kingdom.

## How do I scrape OSCAR by city or postal code?

Use `localities`:

```json
{
  "localities": ["Lisboa", "Madrid", "London"],
  "maxTasksPerLocality": 25
}
```

Postal codes such as `1000-001`, `28001` and `SW1A 1AA` are also accepted. Add `country` only when a name is ambiguous.

## How do I export the results to CSV?

Open the Dataset in Apify and choose **Export → CSV**, or run [`examples/python/export_catalog_csv.py`](../examples/python/export_catalog_csv.py) with an existing `APIFY_RUN_ID`. The script paginates the full Dataset and writes a CSV with the main price and location fields.

## What does the Actor charge for?

One event per unique `task` row delivered to the Dataset. FAQ rows, suggestion rows, duplicate rows and failed requests are not charged. The FREE tier is $0.001 per service row ($1.00 per 1,000 rows), with lower tier prices at higher volume.

## Does it include option tiers and add-ons?

Yes, by default. `includeTaskOptions: true` keeps `options` (prices and durations) and `configurations` (add-ons). Set it to `false` for a lighter export; `pricing.fromPrice` and `optionCount` are still populated.

## Why are some fields null?

A null means the source did not provide the field, or you set `includeTaskOptions: false` so the option rows were omitted. It does not mean zero or an empty string. See [`docs/output-reference.md`](output-reference.md).

## Does the Actor include bookings, worker profiles or live availability?

No. It returns the public service catalog, prices, options, descriptions and media. Bookings, payments, worker profiles and live availability are outside this Actor.

## Is this repository the Actor source code?

No. This is a public integration and documentation repository with examples and samples. The hosted Actor runs on Apify and does not require local source code.
