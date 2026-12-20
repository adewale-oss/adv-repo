import csv

from shipping.fees import quote

COURIERS = ["gig", "dhl", "kwik", "sendbox"]


def cheapest_quotes(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for parcel in csv.DictReader(f):
            express = parcel["express"].strip().lower() == "yes"
            prices = {}
            for courier in COURIERS:
                try:
                    prices[courier] = quote(courier, parcel["weight_kg"], parcel["distance_km"], express)
                except ValueError:
                    continue
            best = min(prices, key=prices.get)
            rows.append((parcel["order"], best, prices[best], prices))
    return rows
