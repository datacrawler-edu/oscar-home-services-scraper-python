# Input reference

The Actor accepts a JSON object. `localities` is required; every other field is optional.

| Field | Type | Required | Example | Description |
| --- | --- | :---: | --- | --- |
| `localities` | array of strings | Yes | `["Lisboa", "SW1A 1AA"]` | City, town, postal code or short address in Portugal, Spain or the United Kingdom. Up to 20 entries. |
| `country` | string | No | `"PT"` | `PT`, `ES`, `GB` or empty. Use it to disambiguate a place name that exists in more than one country. |
| `categories` | array of strings | No | `["cleaning", "repair"]` | Keep only these source categories. Empty means all categories. |
| `search` | string | No | `"sofa"` | Keep services whose English, Spanish or Portuguese title matches this text. Case and accents are ignored. |
| `minPrice` | number | No | `10` | Minimum starting price in the local currency. `0` means no minimum. |
| `maxPrice` | number | No | `120` | Maximum starting price in the local currency. `0` means no maximum. |
| `maxTasksPerLocality` | integer | No | `25` | `0` collects every matching service; otherwise 1-500 per locality, applied after filters. |
| `includeTaskOptions` | boolean | No | `true` | Keep option tiers, prices, durations and add-on configurations. Turning it off omits `options` and `configurations` but keeps `pricing.fromPrice`. |
| `includeFaq` | boolean | No | `false` | Add one `faq` row with the public FAQ sections and answers. |
| `searchQueries` | array of strings | No | `["fridge", "sofa"]` | Up to 10 phrases. Each phrase adds one `search` row with OSCAR's ranked suggestions. |

## Categories

`assemble`, `auto`, `beauty`, `cleaning`, `custom`, `decoration`, `disinfestation`, `energy_efficiency`, `gardening`, `homefix`, `installation`, `laundry`, `maintenance`, `moving`, `pets`, `repair`, `waterproofing`.

Available categories vary by country and city. A category that is not present in the selected area returns no rows.

## Validation and limits

- Maximum localities: 20.
- Maximum `maxTasksPerLocality`: 500.
- Maximum `searchQueries`: 10.
- `minPrice` and `maxPrice` cannot be negative; when both are set, the maximum must be greater than or equal to the minimum.
- Duplicate localities are rejected.
- `search` longer than 80 characters is rejected.
- `googleMapsApiKey` is not part of the public input; location lookup is handled by the hosted Actor.
