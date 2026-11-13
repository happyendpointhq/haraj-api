"""Median asking price of a car model by model year, from Haraj listings.

    python used_car_prices.py كامري --city الرياض --pages 3

Pages through /listings for a model tag (one call per page), keeps used cars with a real
price, and prints the median price per model year. Every listing kept or dropped is
written to CSV with the reason, so the numbers can be checked.
"""

import argparse
import csv
from collections import Counter, defaultdict

from client import get, median, price_sar

parser = argparse.ArgumentParser()
parser.add_argument("tag", nargs="?", default="كامري", help="a model tag such as كامري or يوكن")
parser.add_argument("--city", default="الرياض")
parser.add_argument("--pages", type=int, default=3, help="pages of 50 (1 call each)")
parser.add_argument("--min-price", type=int, default=5000, help="SAR; lower asking prices are dropped")
parser.add_argument("--out", default="car_prices.csv")
args = parser.parse_args()

seen, rows, seller = set(), [], {}
for page in range(1, args.pages + 1):
    data = get("/listings", tag=args.tag, city=args.city, page=page, limit=50)
    for listing in data["listings"]:
        # A page usually carries the first listing of the next page too.
        if listing["listing_id"] in seen:
            continue
        seen.add(listing["listing_id"])
        seller[listing["listing_id"]] = listing.get("author_id")
        car = listing.get("car_info") or {}
        value, kind = price_sar(listing)
        # Many sellers leave condition blank. A blank condition with a mileage is a used
        # car; with no mileage it is usually new dealer stock.
        condition = car.get("condition") or ("USED" if car.get("mileage") else None)
        if not car:
            reason = "not a car"  # drivers, inspection services and parts share car tags
        elif condition != "USED":
            reason = f"condition {condition or 'not stated'}"  # new stock, damaged ("DAMGED")
        elif kind != "price":
            reason = f"price {kind}"
        elif value < args.min_price:
            reason = "price below --min-price"
        else:
            reason = ""
        rows.append(
            {
                "listing_id": listing["listing_id"],
                "model_year": car.get("model_year"),
                "mileage_km": car["mileage"] * 1000 if car.get("mileage") is not None else None,
                "condition": car.get("condition"),
                "fuel": car.get("fuel"),
                "price_sar": value,
                "price_kind": kind,
                "district": listing.get("geo_neighborhood"),
                "title": listing["title"],
                "url": listing["url"],
                "dropped": reason,
            }
        )
    if not data["has_next_page"]:
        break

# The same car is sometimes posted twice; count one per seller, year and price.
kept = {}
for row in rows:
    if row["dropped"]:
        continue
    key = (seller[row["listing_id"]], row["model_year"], row["price_sar"])
    if key in kept:
        row["dropped"] = "duplicate post"
    else:
        kept[key] = row

with open(args.out, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]) if rows else ["listing_id"])
    writer.writeheader()
    writer.writerows(rows)

reasons = Counter(row["dropped"] or "kept" for row in rows)
print(f"{len(rows)} listings: " + ", ".join(f"{n} {r}" for r, n in reasons.most_common()))

by_year = defaultdict(list)
for row in kept.values():
    by_year[row["model_year"]].append(row["price_sar"])
print(f"\nUsed {args.tag} in {args.city}, median asking price by model year:")
for year in sorted(by_year, reverse=True):
    prices = by_year[year]
    print(f"  {year}: {median(prices):>10,.0f} SAR  ({len(prices)} priced, {min(prices):,} to {max(prices):,})")
print(f"\nWrote {len(rows)} rows to {args.out}")
