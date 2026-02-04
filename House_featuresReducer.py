#!/usr/bin/env python3
import sys

current_key = None
total_price = 0.0
total_count = 0
header_printed = False

for line in sys.stdin:
    parts = line.strip().split("\t")
    if len(parts) != 3:
        continue

    key, price, count = parts
    price = float(price)
    count = int(count)

    if not header_printed:
        print("{:<12} {:<12} {:<12} {:<12} {:<15}".format(
            "Bathrooms", "Bedrooms", "Stories", "TotalSales", "AveragePrice"))
        header_printed = True

    if current_key == key:
        total_price += price
        total_count += count
    else:
        if current_key:
            b, br, s = current_key.split('|')
            avg_price = total_price / total_count if total_count else 0
            print("{:<12} {:<12} {:<12} {:<12} {:<15.2f}".format(b, br, s, total_count, avg_price))
        current_key = key
        total_price = price
        total_count = count

# Final key output
if current_key:
    b, br, s = current_key.split('|')
    avg_price = total_price / total_count if total_count else 0
    print("{:<12} {:<12} {:<12} {:<12} {:<15.2f}".format(b, br, s, total_count, avg_price))

