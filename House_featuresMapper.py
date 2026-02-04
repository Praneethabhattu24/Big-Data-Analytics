#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)
header = next(reader, None)  # Skip header

for row in reader:
    try:
        bathrooms = row[20].strip()
        bedrooms = row[21].strip()
        stories = row[22].strip()
        price = row[10].strip()

        if bathrooms and bedrooms and stories and price:
            key = f"{bathrooms}|{bedrooms}|{stories}"
            price_val = float(price)
            print(f"{key}\t{price_val}\t1")
    except (IndexError, ValueError):
        continue
