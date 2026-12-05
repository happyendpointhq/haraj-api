# Haraj API and Scraper

The Haraj API returns listings from haraj.com.sa, one of Saudi Arabia's largest classifieds sites, as
JSON: used and new cars with model year, mileage, condition and fuel, real estate for sale and
rent, phones, electronics, furniture and every other category, with full listing details,
photos, comments, seller profiles and reviews, stores, the community forum, trending
searches and the category tree. It is a REST API, so you get Haraj data in your own code
without building and maintaining a Haraj scraper.

Built and maintained by [Happy Endpoint](https://happyendpoint.com/library/haraj-api?utm_source=github&utm_medium=readme&utm_campaign=haraj-api).

- Subscribe and test every endpoint on RapidAPI: https://rapidapi.com/happyendpoint/api/haraj2
- Product page: https://happyendpoint.com/library/haraj-api?utm_source=github&utm_medium=readme&utm_campaign=haraj-api

---

## At a glance

| | |
|---|---|
| Base URL | `https://haraj2.p.rapidapi.com` |
| Auth | `x-rapidapi-key` and `x-rapidapi-host` headers |
| Endpoints | 38, all `GET` |
| Coverage | Saudi Arabia: every province, city and district Haraj files listings under |
| Categories | Cars, real estate, devices, home and garden, jobs, services, animals and the rest of the Haraj tree |
| Language | Listing text, tags and city names are Arabic; provinces and categories also carry English labels |
| Page size | `limit` up to 50; category lists can be paged 50 pages deep |
| Format | JSON, every response wrapped in `{"success": true, "data": {...}}` |

---

## What data you get

**Listings**
- Keyword search with category, city, price, body style, mileage, condition, fuel, date and dealer filters
- Category browsing by city and district, with model year, trim and device attribute filters
- Listings inside a map box, from a pasted haraj.com.sa link, and the featured listings of a category

**Listing details**
- Full text, price as the seller typed it, photos, video, location down to the district
- Structured fields: `car_info` (model year, mileage, gear, fuel, condition), `real_estate_info` (area, rooms, property age, REGA licence numbers, amenities), `jobs_info` and device attributes
- Public comments, likes, similar listings and related videos

**Sellers and stores**
- Seller listings, public profiles, buyer ratings and reviews, and store pages

**Market signals and reference data**
- Trending search keywords, search and spelling suggestions, and listing counts by region for a category
- Provinces, cities, districts and reverse geocoding, the full category tree, the escrow fee calculator

---

## Quick start

### 1. Get an API key

Subscribe on [RapidAPI](https://rapidapi.com/happyendpoint/api/haraj2). Current plans are listed there. Copy `.env.example` to `.env` and paste your key.

### 2. Make a request

Keywords and city names are Arabic. This searches Camry (كامري) listings in Riyadh (الرياض),
newest first:

```bash
curl "https://haraj2.p.rapidapi.com/search?query=%D9%83%D8%A7%D9%85%D8%B1%D9%8A&city=%D8%A7%D9%84%D8%B1%D9%8A%D8%A7%D8%B6&sort=newest" \
  -H "x-rapidapi-host: haraj2.p.rapidapi.com" \
  -H "x-rapidapi-key: YOUR_RAPIDAPI_KEY"
```

### Python

```bash
pip install -r requirements.txt
cd examples/python
python quickstart.py كامري الرياض
```

```python
from client import get, price_sar

results = get("/search", query="كامري", city="الرياض", sort="newest")
for listing in results["listings"]:
    value, kind = price_sar(listing)  # kind: price, none, short or placeholder
    print(listing["title"], value, kind, (listing["car_info"] or {}).get("model_year"))
```

### JavaScript

```bash
RAPIDAPI_KEY=your_key node examples/javascript/quickstart.mjs كامري الرياض
```

---

## Example response

`GET /listing-details?listing_id=180000147`, trimmed. Values are the example in the API's
public documentation, with seller fields removed. More responses are in [`samples/`](samples/).

```json
{
  "success": true,
  "data": {
    "listing_id": 180000147,
    "title": "اودي A8L 2010 فئه خاصه",
    "url": "https://haraj.com.sa/11180000147/اودي_A8L_2010_فئه_خاصه/",
    "post_date": 1777949026,
    "city": "الرياض",
    "geo_city": "الرياض",
    "geo_neighborhood": "الخليج",
    "tags": ["حراج السيارات", "اودي", "A8"],
    "price": { "input_price": "25", "formatted_price": "25" },
    "status": true,
    "comment_count": 7,
    "car_info": {
      "model_year": 2011,
      "mileage": 100,
      "gear": "AUTO",
      "fuel": "GASOLINE",
      "condition": "USED",
      "sell_or_waiver": "SELL",
      "car_or_related": "CAR"
    }
  }
}
```

The price here is `"25"`: the seller means 25,000 SAR. See "Things to know" below.

---

## Endpoints

Base URL: `https://haraj2.p.rapidapi.com`

### Listings

| Endpoint | Returns |
|---|---|
| `GET /search` | Listings matching a keyword, with category, city, body style, price, photo, video, date, location, dealer, condition, fuel and mileage filters |
| `GET /listings` | Listings in a category and city without a keyword, with district, model year, trim, body style and device attribute filters |
| `GET /map-listings` | Listings inside a map box given by its north, south, east and west edges |
| `GET /listings-by-url` | The listings behind a pasted haraj.com.sa category, city, search or seller link |
| `GET /promoted-listings` | The featured listings Haraj shows for a category, make or model |

### Listing details

| Endpoint | Returns |
|---|---|
| `GET /listing-details` | One listing in full: text, price, photos, location and structured car, real estate, jobs and device fields |
| `GET /listing-details-by-url` | The same, from a haraj.com.sa listing link |
| `GET /similar-listings` | The similar listings Haraj shows on a listing's page, in their labelled groups |
| `GET /listing-comments` | Public comments on a listing: questions, offers and seller replies |
| `GET /related-videos` | Related video listings, each with a playable MP4 link |
| `GET /listing-likes` | A listing's like count |
| `GET /listing-video` | The video attached to a listing |

### Sellers and stores

| Endpoint | Returns |
|---|---|
| `GET /seller-listings` | A seller's open listings, most recent activity first |
| `GET /seller-profile` | A seller's public profile: registration date, followers, rating summary and badges |
| `GET /seller-profile-by-id` | The same profile by seller id |
| `GET /seller-reviews` | Reviews buyers left on a seller, with the seller's replies |
| `GET /sellers` | The real estate advertiser directory, by category and city |
| `GET /seller-contact` | The phone number a real estate advertiser publishes in that directory |
| `GET /store-details` | A seller's store page: description, location, published contacts and badges |

### Categories and search help

| Endpoint | Returns |
|---|---|
| `GET /categories` | The category tree one level at a time, with Arabic tags and English labels |
| `GET /tag-suggestions` | The category path a keyword belongs to, most specific tag first |
| `GET /tag-details` | The category id and tree level of exact tag names |
| `GET /search-suggestions` | Popular search phrases that start with the text typed so far |
| `GET /spelling-suggestions` | "Did you mean" corrections for a misspelled search word |
| `GET /trending-keywords` | Keywords trending in Haraj searches over the last 1 to 14 days |
| `GET /tag-regions` | Regions ranked by how many listings they have in one category |
| `GET /attribute-values` | The values of a device or watch attribute in a category, with listing counts |

### Places

| Endpoint | Returns |
|---|---|
| `GET /provinces` | Saudi provinces with Arabic and English names |
| `GET /cities` | The cities of a province, spelled as the city filter needs them |
| `GET /neighborhoods` | The districts of a city |
| `GET /reverse-geocode` | The district, city and province of a latitude and longitude |

### Forum, live and utilities

| Endpoint | Returns |
|---|---|
| `GET /forum-posts` | The community forum feed, newest first, with votes |
| `GET /forum-post-details` | One forum post in full |
| `GET /forum-comments` | The comments on a forum post |
| `GET /live-streams` | Live shopping streams open right now |
| `GET /escrow-fee` | The Haraj escrow fee and buyer's total for a price in SAR |
| `GET /coin-packages` | The coin bundles Haraj sells to sellers for promoting listings |
| `GET /status` | Service health |

---

## Things to know about the data

These come from running the examples against the live API on 28 October 2026, mostly on
Camry (كامري) listings in Riyadh. They are the mistakes that produce wrong numbers rather
than errors.

- **Most listings have no usable price.** Of 147 recent Riyadh Camry listings, 55 had no
  price at all and only 11 were used cars with a real asking price. Haraj sellers often write
  "على السوم" (open to offers) instead. Page deep before you trust a median.
- **Prices are whatever the seller typed.** We saw `"35"` and `"107"` meaning 35,000 and
  107,000 SAR, `"1"` and `"1000"` as filler, and 999,999, 1,111,111, 5,555,555 and 7,777,777 as
  placeholders on new cars. `client.price_sar()` labels each price as `price`, `short`,
  `placeholder` or `none` so you can choose what to keep.
- **New dealer stock is mixed in.** 56 of the 147 Camry listings were `condition: "NEW"`.
  Many used cars leave `condition` blank but give a mileage; `used_car_prices.py` counts those
  as used. The damaged-car value is spelled `"DAMGED"`.
- **Mileage is in thousands of km.** `car_info.mileage: 200` is 200,000 km.
- **A car tag does not mean a car.** Drivers for hire, inspection services, gearboxes and
  spare parts were all tagged كامري. Rows with an empty `car_info` are not cars.
- **Keyword search is loose.** A search for كامري also returned كامرة تصوير, a camera. Check
  that the keyword is in the row's `tags`; `new_listings_watch.py` does.
- **City names must match Haraj's spelling exactly.** `city=جدة` returns a 400 that says Haraj
  spells it `جده`. Take city names from `/cities`.
- **Pages overlap by one listing.** A page of `limit=50` returned 51 rows: the extra one is
  the first listing of the next page. De-duplicate on `listing_id` when you page.
- **The same car can be posted twice.** Two identical Camry posts from one seller came back
  with consecutive ids. `used_car_prices.py` keeps one per seller, model year and price.
- **The model year tag and the title can disagree.** A listing titled "كامري 2027" had
  `model_year: 2017`. Use `car_info.model_year`, and expect a few impossible years.
- **English keywords map poorly.** `/tag-suggestions?keyword=camry` returned spare parts and
  the cars section rather than the كامري tag. Use the Arabic name.
- **Apartment rentals rarely state a rent.** None of 51 recent Riyadh apartment-for-rent
  listings set a price, and many were requests ("مطلوب", wanted) rather than offers.
- **`post_date` is Unix seconds.** `client.posted()` converts it.

---

## Examples in this repo

| File | What it does |
|---|---|
| [`examples/python/quickstart.py`](examples/python/quickstart.py) | Keyword search in a city, newest first, then the first listing in full with its car details |
| [`examples/python/used_car_prices.py`](examples/python/used_car_prices.py) | Median asking price of a used car model by model year, with every dropped listing and the reason in the CSV |
| [`examples/python/new_listings_watch.py`](examples/python/new_listings_watch.py) | New listings under a price since the last run, for a cron job or a GitHub Action |
| [`examples/javascript/quickstart.mjs`](examples/javascript/quickstart.mjs) | The quickstart in Node 18+, no dependencies |
| [`samples/`](samples/) | Documented example responses for seven endpoints |

---

## API or your own Haraj scraper

A homemade Haraj scraper works until the site changes its pages or its internal API, or
blocks the traffic, and then it returns nothing or the wrong fields. This API returns the
same listings as documented JSON with structured car and real estate fields, so the work you
keep is the analysis, not the parser. If you need a one-off export or a recurring feed rather
than API calls, [contact us](https://happyendpoint.com/contact?utm_source=github&utm_medium=readme&utm_campaign=haraj-api).

---

## No-code scrapers on Apify

Prefer a form to code? We publish a Haraj scraper on the Apify Store. Fill in the input, run it once or on a schedule, and export the results as JSON, CSV or Excel. Runs are billed to your own Apify account. For live data inside an app, use this API.

| Actor | What it collects |
|---|---|
| [Haraj Scraper: Saudi Classified Ads and Cars](https://apify.com/happyendpoint/haraj-listings-search-scraper) | Search Haraj, the Saudi classifieds site, by keyword, category, city or map area. Each ad comes with title, text, price, city, date, tags, photos and author details. Filter cars by model year, body style, fuel and mileage, or follow a Haraj page link. |

How the actors, this API and our datasets compare: [Haraj scraper guide](https://happyendpoint.com/haraj-scraper?utm_source=github&utm_medium=readme&utm_campaign=haraj-api). All 59 of our actors, for 27 platforms: [happyendpoint-apify-actors](https://github.com/happyendpointhq/happyendpoint-apify-actors).

---

## Use it from Claude, Cursor or any MCP client

RapidAPI exposes every endpoint as an MCP tool, so an AI assistant can search Haraj without
code:

```json
{
  "mcpServers": {
    "haraj": {
      "command": "npx",
      "args": [
        "mcp-remote",
        "https://mcp.rapidapi.com",
        "--header",
        "x-api-host: haraj2.p.rapidapi.com",
        "--header",
        "x-api-key: YOUR_RAPIDAPI_KEY"
      ]
    }
  }
}
```

| Client | Config path |
|---|---|
| Claude Desktop (macOS) | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop (Windows) | `%APPDATA%\Claude\claude_desktop_config.json` |
| Cursor | `~/.cursor/mcp.json` |
| Claude Code | `.mcp.json` in your project root |

---

## FAQ

### Is there a Haraj API?

Haraj does not publish a public developer API for its listings. This API, built and
maintained by Happy Endpoint and independent of Haraj, returns haraj.com.sa listings, details,
sellers and categories as REST and JSON.

### Can I get Saudi used car prices from Haraj?

Yes. `/listings` with a model tag (for example كامري) and a city returns listings with
`car_info.model_year`, `mileage`, `condition` and the asking price.
[`used_car_prices.py`](examples/python/used_car_prices.py) turns them into a median price by
model year and shows which listings it dropped and why.

### Can I search Haraj in English?

Partly. Provinces and categories carry English labels, but listing text, tags and city names
are Arabic, and English keywords match poorly. Search with the Arabic name (كامري, not camry),
or use `/spelling-suggestions` and `/search-suggestions` to find the phrase Haraj uses.

### How do I use the Haraj API in Python?

Install `requests`, set `RAPIDAPI_KEY`, and call the endpoints with the two RapidAPI headers.
[`examples/python/client.py`](examples/python/client.py) is a short client with helpers for
Haraj prices and dates, and the other scripts in that folder are ready to run.

### Can I get alerts for new Haraj listings?

Yes. [`new_listings_watch.py`](examples/python/new_listings_watch.py) checks listings posted in
the last day under a price you set, prints only the ones it has not reported before, and uses
one call per run, so it fits a cron job or a scheduled GitHub Action.

### Is there a free Haraj API?

Plans, including what each one allows, are on the
[RapidAPI listing](https://rapidapi.com/happyendpoint/api/haraj2), where every endpoint can also
be tested in the browser.

### Where is the documentation?

Every endpoint, parameter and response is documented on the RapidAPI listing, and the endpoint
tables above summarise them. Example responses are in [`samples/`](samples/).

---

## Related repos

- [aqar-api](https://github.com/happyendpointhq/aqar-api) - Saudi property listings from Aqar
- [wasalt-api](https://github.com/happyendpointhq/wasalt-api) - Saudi real estate with REGA licence data
- [uae-real-estate-api](https://github.com/happyendpointhq/uae-real-estate-api) - asking versus paid prices in Dubai
- [yad2-api](https://github.com/happyendpointhq/yad2-api) - Israel listings with registered sale prices
- [awesome-alternative-data](https://github.com/happyendpointhq/awesome-alternative-data) - alternative data sources for investment research

---

## Disclaimer

Happy Endpoint is an independent provider. This project is **not affiliated
with, endorsed by, sponsored by, or connected to** any of the websites,
platforms, retailers, or marketplaces referenced here or reachable through the
underlying APIs.

All product names, brands, trademarks, and registered trademarks are the
property of their respective owners. Any reference to them is descriptive only,
to identify the subject matter of the data, and does not imply any association
or endorsement.

Users are responsible for ensuring their use of any data complies with
applicable laws and the terms of service of the relevant source.

---

## About Happy Endpoint

[Happy Endpoint](https://happyendpoint.com) builds and maintains real-time data
APIs for property portals, retailers, and marketplaces. All APIs are available on
RapidAPI with a free tier.

- Catalogue: [happyendpoint.com/library](https://happyendpoint.com/library)
- Datasets: [happyendpoint.com/datasets](https://happyendpoint.com/datasets)
- Documentation: [docs.happyendpoint.com](https://docs.happyendpoint.com)
- Contact: hello@happyendpoint.com

## Licence

MIT. See [LICENSE](LICENSE).
