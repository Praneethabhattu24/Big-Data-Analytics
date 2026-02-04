#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)
header = next(reader, None)  # Skip header

for row in reader:
    try:
        year = row[14]             # latest_saleyear (index 14)
        price = row[10]            # latestPrice (index 10)

        if year.strip() and price.strip():
            price_val = float(price)
            print(f"{year}\t{price_val}\t1")
    except (IndexError, ValueError):
        continue
