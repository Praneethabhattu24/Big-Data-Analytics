#!/usr/bin/env python3
# mapper_bedrooms_lotsize.py

import sys
import csv

def read_input(file):
    for line in file:
        yield line.strip()

def main():
    reader = csv.reader(read_input(sys.stdin))

    try:
        header = next(reader)
    except StopIteration:
        sys.exit(0)

    for row in reader:
        try:
            if len(row) >= 22:
                num_bedrooms = int(row[21].strip())
                lot_size = float(row[16].strip())

                if num_bedrooms > 0 and lot_size > 0:
                    print(f"{num_bedrooms}\t{lot_size}")
        except Exception:
            continue

if __name__ == "__main__":
    main()
