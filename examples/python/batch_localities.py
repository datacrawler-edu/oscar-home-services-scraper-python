"""Run several localities and filters in one hosted Actor run."""

from __future__ import annotations

import json
import os
from collections import Counter
from datetime import timedelta
from urllib.request import Request, urlopen

from apify_client import ApifyClient

ACTOR_ID = "datascraperes~oscar-home-services-scraper"

RUN_INPUT = {
    "localities": ["Lisboa", "Madrid", "London"],
    "categories": ["cleaning"],
    "maxTasksPerLocality": 5,
}


def main() -> None:
    token = os.environ.get("APIFY_API_TOKEN")
    if not token:
        raise SystemExit("Set APIFY_API_TOKEN before running this example.")

    client = ApifyClient(token, max_retries=1)
    request = Request(
        f"https://api.apify.com/v2/acts/{ACTOR_ID}/runs"
        "?timeout=240&maxTotalChargeUsd=0.05",
        data=json.dumps(RUN_INPUT).encode("utf-8"),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        method="POST",
    )
    with urlopen(request, timeout=30) as response:
        run_id = json.load(response)["data"]["id"]

    run = client.run(run_id).wait_for_finish(wait_duration=timedelta(seconds=300))
    if run is None or run.status != "SUCCEEDED":
        raise RuntimeError(f"Inspect run {run_id} before starting another run.")

    counts: Counter[str] = Counter()
    examples: list[str] = []
    for item in client.dataset(run.default_dataset_id).iterate_items():
        if item.get("recordType") != "task":
            continue
        location = item.get("location") or {}
        locality = str(location.get("locality") or "unknown")
        counts[locality] += 1
        if len(examples) < 5:
            title = ((item.get("task") or {}).get("titles") or {}).get("en")
            price = (item.get("pricing") or {}).get("fromPrice")
            examples.append(f"{locality}: {title} from {price} {location.get('currency')}")

    print("Rows by locality:", dict(counts))
    print("Examples:")
    for line in examples:
        print(" -", line)


if __name__ == "__main__":
    main()
