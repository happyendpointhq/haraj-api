"""Watch Haraj for new listings under a price, and print only the ones not seen before.

    python new_listings_watch.py كامري --city الرياض --max-price 40000

Run it on a schedule (cron, a GitHub Action). Each run is one call: listings posted in the
last day, newest first. Ids already reported are kept in seen.json next to the script.
"""

import argparse
import json
import os

from client import get, posted, price_sar

parser = argparse.ArgumentParser()
parser.add_argument("query", nargs="?", default="كامري", help="a keyword that is also a Haraj tag")
parser.add_argument("--city", default="الرياض", help="spelled as /cities returns it (جده, not جدة)")
parser.add_argument("--min-price", type=int, default=5000, help="SAR")
parser.add_argument("--max-price", type=int, default=40000, help="SAR")
parser.add_argument("--state", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "seen.json"))
args = parser.parse_args()

seen = set(json.load(open(args.state))) if os.path.exists(args.state) else set()

data = get(
    "/search",
    query=args.query,
    city=args.city,
    posted_within="1_day",
    sort="newest",
    hide_dealers="true",
    limit=50,
)

new = []
for listing in data["listings"]:
    if listing["listing_id"] in seen:
        continue
    seen.add(listing["listing_id"])
    # Keyword search also matches near spellings: كامري (Camry) finds كامرة (a camera).
    # Keep listings that carry the keyword as a tag.
    if args.query not in listing["tags"]:
        continue
    value, kind = price_sar(listing)
    # Keep real prices only: a short form such as "35" (35,000) or no price at all would
    # otherwise look like a bargain.
    if kind == "price" and args.min_price <= value <= args.max_price:
        new.append((value, listing))

for value, listing in sorted(new, key=lambda pair: pair[0]):
    print(f"{value:>9,} SAR  {posted(listing):%Y-%m-%d %H:%M}  {listing['geo_neighborhood'] or '-':<14} {listing['title'][:45]}")
    print(f"               {listing['url']}")
print(f"{len(new)} new listings at or under {args.max_price:,} SAR ({len(data['listings'])} checked)")

json.dump(sorted(seen), open(args.state, "w"))
