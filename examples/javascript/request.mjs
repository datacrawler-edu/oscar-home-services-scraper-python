import fs from 'node:fs/promises';
import { ApifyClient } from 'apify-client';

const token = process.env.APIFY_API_TOKEN;
if (!token) {
  throw new Error('Set APIFY_API_TOKEN before running this example.');
}

const runInput = JSON.parse(
  await fs.readFile(new URL('../../data/sample-input.json', import.meta.url), 'utf8'),
);

const client = new ApifyClient({ token, maxRetries: 0 });
const run = await client.actor('datascraperes/oscar-home-services-scraper').call(runInput, {
  timeout: 180,
  maxTotalChargeUsd: 0.01,
  log: null,
});
if (run.status !== 'SUCCEEDED') throw new Error(`Inspect run ${run.id}: ${run.status}`);

const items = [];
let offset = 0;
while (true) {
  const page = await client.dataset(run.defaultDatasetId).listItems({ offset, limit: 1000 });
  items.push(...page.items);
  offset += page.items.length;
  if (!page.items.length || offset >= page.total) break;
}

console.log(JSON.stringify(items.slice(0, 5), null, 2));
