"""Exact bill splitter using Decimal and Fraction."""

from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction

PAISA = Decimal("0.01")


def to_money(value):
    """Return a Decimal rounded to two decimal places."""
    return Decimal(str(value)).quantize(PAISA, rounding=ROUND_HALF_UP)


def add_tip(bill, tip_percent):
    """Add a tip percentage and return an exact two-decimal money value."""
    bill = to_money(bill)
    tip = Decimal(str(tip_percent)) / Decimal("100")
    return to_money(bill * (Decimal("1") + tip))


def split_equally(total, people):
    """Split total into equal shares, distributing leftover paisa fairly."""
    total = to_money(total)
    if people <= 0:
        raise ValueError("Number of people must be greater than zero.")

    total_paisa = int(total * 100)
    each, leftover = divmod(total_paisa, people)

    shares = []
    for i in range(people):
        extra_paisa = 1 if i < leftover else 0
        shares.append(Decimal(each + extra_paisa) / Decimal("100"))

    return shares


def split_by_fractions(total, fractions):
    """Split total by exact fractions; the fractions must add up to 1."""
    total = to_money(total)
    parts = [Fraction(part) for part in fractions]

    if not parts:
        raise ValueError("Please provide at least one fraction.")
    if any(part < 0 for part in parts):
        raise ValueError("Fractions cannot be negative.")
    if sum(parts, Fraction(0, 1)) != 1:
        raise ValueError("Parts must add up to 1.")

    shares = [
        to_money(total * Decimal(part.numerator) / Decimal(part.denominator))
        for part in parts
    ]

    # Correct any rounding difference so the shares equal the original total.
    shares[-1] += total - sum(shares, Decimal("0.00"))
    return shares


def main():
    print("0.1 + 0.2 =", 0.1 + 0.2)
    print("0.1 + 0.2 == 0.3 ?", 0.1 + 0.2 == 0.3)

    try:
        bill = Decimal(input("\nBill amount (Rs): "))
        tip_percent = Decimal(input("Tip percent (e.g. 10): "))
        people = int(input("How many friends? "))

        if bill < 0 or tip_percent < 0:
            raise ValueError("Bill and tip cannot be negative.")

        total = add_tip(bill, tip_percent)
        shares = split_equally(total, people)

        print(f"\nTotal with tip: Rs {total:.2f}")
        for number, share in enumerate(shares, start=1):
            print(f"  Friend {number} pays Rs {share:.2f}")
        print(f"Check: shares add up to Rs {sum(shares, Decimal('0.00')):.2f}")

        print("\nUneven split example (1/2, 1/3, 1/6):")
        uneven = split_by_fractions(total, ["1/2", "1/3", "1/6"])
        for fraction, share in zip(["1/2", "1/3", "1/6"], uneven):
            print(f"  {fraction} -> Rs {share:.2f}")
        print(f"Check: shares add up to Rs {sum(uneven, Decimal('0.00')):.2f}")

    except (ValueError, ArithmeticError) as error:
        print("Input error:", error)


if __name__ == "__main__":
    main()
# Bill splitting uses Decimal to avoid floating-point money errors.
