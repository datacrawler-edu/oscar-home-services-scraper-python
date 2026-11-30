# Use cases

Each case uses the hosted Actor and the fields documented in the input and output references.

## Compare cleaning prices across Lisboa, Madrid and London

Input:

```json
{
  "localities": ["Lisboa", "Madrid", "London"],
  "categories": ["cleaning"],
  "maxTasksPerLocality": 50
}
```

Inspect `task.titles.en`, `pricing.fromPrice`, `location.currency` and `options`. Group the rows by `location.locality` and compare the starting price for the same service title. UK rows are in GBP; PT and ES rows are in EUR.

## Track a specific service such as fridge repair

Input:

```json
{
  "localities": ["Lisboa", "Madrid"],
  "categories": ["repair"],
  "search": "fridge"
}
```

`search` matches the English, Spanish and Portuguese titles plus the task type, so a service is not lost when the local title uses a different word. Inspect `task.type`, `task.titles` and the option ladder.

## Export a full city catalog to CSV

Input:

```json
{
  "localities": ["Lisboa"],
  "maxTasksPerLocality": 0,
  "includeTaskOptions": false
}
```

This returns the complete matching catalog without the large option arrays. `pricing.fromPrice` is still populated. Use [`examples/python/export_catalog_csv.py`](../examples/python/export_catalog_csv.py) or the Dataset **Export** button to create a CSV.

## Resolve a postal code instead of a city name

Input:

```json
{
  "localities": ["1000-001", "SW1A 1AA"],
  "maxTasksPerLocality": 5
}
```

The Actor resolves the postal code to a service area and returns `location.postalCode`, `location.locality` and `location.area` so you can verify the result. You can also enter a short address such as `10 Downing Street, London SW1A 2AA`.

## Build a price snapshot for a scheduled report

Run the same input on an Apify Schedule and keep the Dataset from each run. Compare `pricing.fromPrice` and `task.updatedAt` between snapshots to find price or catalog changes. The Actor does not claim a price history; each run is a point-in-time snapshot.
