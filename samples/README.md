# Sample responses

Example `200` responses for seven Haraj API endpoints, copied from the API's public
documentation. Long arrays are cut to their first three items, and seller usernames, ids
and handles are removed. Field names and values are otherwise unchanged. File names follow
the endpoint path.

| File | Request |
|---|---|
| `cities.json` | `GET /cities?province_id=6` |
| `categories.json` | `GET /categories` (top level of the category tree) |
| `tag-suggestions.json` | `GET /tag-suggestions?keyword=كامري` |
| `trending-keywords.json` | `GET /trending-keywords` |
| `search.json` | `GET /search` (keyword search rows) |
| `listings.json` | `GET /listings` (category browse rows) |
| `listing-details.json` | `GET /listing-details?listing_id=180000147` |

They are useful for writing parsers and tests before you subscribe. Live data changes
by the minute, so do not hard-code these values.
