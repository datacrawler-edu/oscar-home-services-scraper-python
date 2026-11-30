# Output reference

The default Dataset contains one JSON object per row. `recordType` tells you which kind of row it is.

| Field | Type | Always present | Description |
| --- | --- | :---: | --- |
| `recordType` | string | Yes | `task`, `faq` or `search`. |
| `recordId` | string | Yes | Stable identity used for duplicate protection. |
| `location` | object | Yes | Resolved locality, area, country, currency and coordinates. |
| `category` | string or null | No | Source category for a `task` row. |
| `categoryTitle` | object | No | Localized category title (`en`, `es`, `pt`). |
| `task` | object | No | Service identity, titles, descriptions and timestamps. |
| `pricing` | object | No | Starting price, currency, option count and configuration flag. |
| `options` | array | No | Option tiers; empty when `includeTaskOptions` is false. |
| `configurations` | array | No | Add-on configurations; empty when `includeTaskOptions` is false. |
| `content` | object | No | Included, not-included and ideal-for lists plus notes. |
| `media` | object | No | Photos, thumbnails and icon. |
| `flags` | object | No | Availability and service flags from OSCAR. |
| `prosAroundYou` | array | No | Anonymous teaser of professionals; not a worker profile. |
| `source` | object | No | Public catalog source and task page URL. |
| `scrapedAt` | string | Yes | ISO timestamp for the run. |

## Location block

| Field | Meaning |
| --- | --- |
| `requested` | What you entered, for example `Lisboa` or `SW1A 1AA`. |
| `locality` | Resolved city or town name. |
| `countryCode` | `PT`, `ES` or `GB`. |
| `postalCode` | Postal code used for the request, or `null`. |
| `area` / `areaId` | OSCAR service area name and identifier. |
| `region` | OSCAR region or admin area. |
| `country` / `currency` | Country name and currency code. |
| `latitude` / `longitude` | Coordinates sent to OSCAR. |

## Pricing block

`fromPrice` is a number in the local currency, or `null` when the service has no price. `fromPriceText` keeps the source text. `optionCount` and `hasOptions` describe the real service options even when `includeTaskOptions` is false and the `options` array is omitted.

## Nulls

A null value means the source did not provide that field, or you opted out of option rows with `includeTaskOptions: false`. Null is not an empty string and not a zero price.
