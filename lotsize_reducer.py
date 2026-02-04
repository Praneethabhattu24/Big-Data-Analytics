#!/usr/bin/env python3
# reducer_avg_lotsize_per_bedrooms.py

import sys

def main():
    current_bedrooms = None
    total_lotsize = 0.0
    count = 0

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue

        try:
            bedrooms, lot_size = line.split('\t')
            bedrooms = int(bedrooms)
            lot_size = float(lot_size)
        except ValueError:
            continue

        if current_bedrooms is None:
            current_bedrooms = bedrooms

        if bedrooms == current_bedrooms:
            total_lotsize += lot_size
            count += 1
        else:
            avg_lotsize = total_lotsize / count if count > 0 else 0
            print(f"{current_bedrooms}\t{avg_lotsize:.2f}")

            # Reset for new bedroom count
            current_bedrooms = bedrooms
            total_lotsize = lot_size
            count = 1

    # Final output
    if current_bedrooms is not None:
        avg_lotsize = total_lotsize / count if count > 0 else 0
        print(f"{current_bedrooms}\t{avg_lotsize:.2f}")

if __name__ == "__main__":
    main()
