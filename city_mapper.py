#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)
header = next(reader, None)  # Skip header row

for row in reader:
    try:
        city = row[0].strip()          # city (index 0)
        latest_price = row[10].strip() # latestPrice (index 10)

        if city and latest_price:
            price_val = float(latest_price)
            print(f"{city}\t{price_val}\t1")
    except (IndexError, ValueError):
        continue
