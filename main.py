"""Best One Line of Python: write the entry to /output/entry.txt.

The entry is a single line of Python that validates a payment-card number
with the Luhn checksum: it doubles every second digit from the right,
subtracts 9 when a doubling passes 9, and checks the total is a multiple
of 10. The line below is the whole entry; this program only writes it out,
unchanged, so the graded run is deterministic.
"""

import os

LINE = "print(sum((int(d)*2-9 if int(d)*2>9 else int(d)*2) if i%2 else int(d) for i,d in enumerate('4532015112830366'[::-1]))%10==0)"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
