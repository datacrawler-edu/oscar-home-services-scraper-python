"""Export an existing hosted Actor run to CSV."""

from __future__ import annotations

import csv
import os
from pathlib import Path

from apify_client import ApifyClient

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data" / "oscar-catalog-export.csv"


def main() -> None:
    token = os.environ.get("APIFY_API_TOKEN")
    run_id = os.environ.get("APIFY_RUN_ID")
    if not token:
        raise SystemExit("Set APIFY_API_TOKEN before running this example.")
    if not run_id:
        raise SystemExit("Set APIFY_RUN_ID to an existing run that you own.")

    client = ApifyClient(token, max_retries=1)
    run = client.run(run_id).get()
    if run is None:
        raise SystemExit(f"Run {run_id} was not found in this account.")
    if not run.default_dataset_id:
        raise SystemExit(f"Run {run_id} has no default Dataset.")

    fields = [
        "recordType",
        "recordId",
        "category",
        "categoryTitleEn",
        "taskTitleEn",
        "fromPrice",
        "currency",
        "locality",
        "area",
        "countryCode",
        "postalCode",
        "taskPageUrl",
    ]
    rows = 0
    with OUTPUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for item in client.dataset(run.default_dataset_id).iterate_items():
            location = item.get("location") or {}
            task = item.get("task") or {}
            writer.writerow(
                {
                    "recordType": item.get("recordType"),
                    "recordId": item.get("recordId"),
                    "category": item.get("category"),
                    "categoryTitleEn": (item.get("categoryTitle") or {}).get("en"),
                    "taskTitleEn": (task.get("titles") or {}).get("en"),
                    "fromPrice": (item.get("pricing") or {}).get("fromPrice"),
                    "currency": location.get("currency"),
                    "locality": location.get("locality"),
                    "area": location.get("area"),
                    "countryCode": location.get("countryCode"),
                    "postalCode": location.get("postalCode"),
                    "taskPageUrl": (item.get("source") or {}).get("taskPageUrl"),
                }
            )
            rows += 1

    print(f"Wrote {rows} rows to {OUTPUT}")


if __name__ == "__main__":
    main()
