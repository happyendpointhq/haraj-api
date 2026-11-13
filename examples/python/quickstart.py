"""Search Haraj for a keyword in one city, then open the newest listing.

    python quickstart.py كامري الرياض

Keywords and city names are Arabic, as Haraj spells them (/cities lists the city names).
"""

import sys

from client import get, posted, price_sar

query = sys.argv[1] if len(sys.argv) > 1 else "كامري"
city = sys.argv[2] if len(sys.argv) > 2 else "الرياض"

# 1. Keyword search, newest first.
results = get("/search", query=query, city=city, sort="newest", limit=20)
listings = results["listings"]
print(f"{len(listings)} listings for {query} in {city}\n")
for listing in listings:
    value, kind = price_sar(listing)
    shown = f"{value:,} SAR" if kind == "price" else kind
    print(f"{listing['listing_id']}  {posted(listing):%Y-%m-%d %H:%M}  {shown:>14}  {listing['title'][:50]}")

if not listings:
    raise SystemExit("Nothing found. Try another keyword or leave the city out.")

# 2. The first listing in full, with its structured car (or real-estate, jobs) details.
listing = get("/listing-details", listing_id=listings[0]["listing_id"])
print(f"\n{listing['title']}\n{listing['url']}")
print(f"District: {listing['geo_neighborhood'] or '-'}, {listing['geo_city']}")
print(f"Tags: {', '.join(listing['tags'])}")
car = listing.get("car_info") or {}
if car:
    # mileage is in thousands of km
    mileage = f"{car['mileage']:,}k km" if car.get("mileage") is not None else "-"
    print(f"Car: model year {car.get('model_year')}, {mileage}, {car.get('condition')}, {car.get('fuel')}")
print(f"{listing['comment_count']} comments, {len(listing['images'])} photos")
