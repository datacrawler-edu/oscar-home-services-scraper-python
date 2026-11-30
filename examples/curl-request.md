# cURL request

Set `YOUR_APIFY_TOKEN` and the input fields with values supported by the Actor. The command reads the sample input from this repository.

```bash
curl --request POST \
  "https://api.apify.com/v2/acts/datascraperes~oscar-home-services-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN&maxTotalChargeUsd=0.01" \
  --header "Content-Type: application/json" \
  --data @../data/sample-input.json
```

The synchronous endpoint waits for the run to finish and returns the default Dataset items. For longer jobs, start an asynchronous run and read its Dataset after completion.

## Asynchronous alternative

```bash
curl --request POST \
  "https://api.apify.com/v2/acts/datascraperes~oscar-home-services-scraper/runs?token=YOUR_APIFY_TOKEN&maxTotalChargeUsd=0.01" \
  --header "Content-Type: application/json" \
  --data @../data/sample-input.json
```

Use the returned run ID with `GET /v2/actor-runs/{runId}` and `GET /v2/datasets/{datasetId}/items`.
