#!/usr/bin/env python3
import sys

current_city = None
total_price = 0.0
total_count = 0
header_printed = False

for line in sys.stdin:
    parts = line.strip().split("\t")
    if len(parts) != 3:
        continue

    city, price, count = parts
    price = float(price)
    count = int(count)

    if not header_printed:
        print("{:<20} {:<12} {:<15}".format("city", "totalSales", "averagePrice"))
        header_printed = True

    if current_city == city:
        total_price += price
        total_count += count
    else:
        if current_city:
            avg_price = total_price / total_count if total_count else 0
            print("{:<20} {:<12} {:<15.2f}".format(current_city, total_count, avg_price))
        current_city = city
        total_price = price
        total_count = count

# Final city's output
if current_city:
    avg_price = total_price / total_count if total_count else 0
    print("{:<20} {:<12} {:<15.2f}".format(current_city, total_count, avg_price))
