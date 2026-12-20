"""Print the cheapest courier for every parcel in a CSV file.

Usage: python quotes.py parcels.csv
"""
import sys

from shipping.report import cheapest_quotes


def main():
    for order, best, price, prices in cheapest_quotes(sys.argv[1]):
        others = "  ".join(f"{c}={p}" for c, p in prices.items())
        print(f"{order:<8} cheapest={best:<8} {price:>10}   ({others})")


if __name__ == "__main__":
    main()
