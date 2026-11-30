# Run OSCAR Home Services Catalog Scraper without code

You can use the hosted Actor from the Apify web interface without installing a package or writing a script.

## Step-by-step

1. Open [OSCAR Home Services Catalog Scraper on Apify](https://apify.com/datascraperes/oscar-home-services-scraper?fpr=edudata).
2. Select the **Input** tab.
3. Enter one or more localities in **Localities**, for example `Lisboa`, `Madrid`, `London`, `1000-001` or `SW1A 1AA`.
4. Optionally choose categories, a service-name search, a price range and a maximum number of services per locality. Click **Start**.
5. When the run finishes, open the **Dataset** tab.
6. Review the returned rows and export the Dataset as JSON, CSV or Excel.

## First test

Start with the example in [`data/sample-input.json`](../data/sample-input.json). It uses a small, sanitized input so you can verify the output before sending a larger batch.

## Use the monthly free usage credit

Apify's Free plan currently includes **$5 in monthly prepaid usage** for the Apify Store or your own Actors, and no credit card is required to start. Use a small input first so you can test the Actor while credit is available. The credit is not unlimited, and unused credit expires at the end of the billing cycle.

See the [current Apify pricing](https://apify.com/pricing?fpr=edudata) for the current terms.

## What to check in the output

- `recordType` should be `task` for service rows.
- `location.locality`, `location.area` and `location.countryCode` should match the place you entered.
- `pricing.fromPrice` is the starting price in `location.currency`.
- `options` contains the option ladder unless you turned `includeTaskOptions` off.
- The run summary in the key-value store (`SUMMARY`) shows whether collection completed or some localities were unavailable.

## Larger runs

Up to 20 localities are accepted per run, with up to 500 matching services per locality. For a large market study, split the list into several runs and keep `maxTasksPerLocality` at a size you can review. Services are billed per unique `task` row delivered; FAQ rows, suggestion rows, duplicates and failed requests are not charged.

The web interface also supports saving the input, scheduling the Actor and running it from an Apify Task.
