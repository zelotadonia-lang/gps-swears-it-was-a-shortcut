"""The Toll Road Discount.

Writes the GPS's one-line excuse to /output/entry.txt.
"""

import os


ENTRY = "I took the toll road off your route to save you $2.50. The detour cost forty minutes and one friendship."


def main():
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
