"""Solutions for exercises E1-E4 from the lab."""


def e1():
    print("E1")
    print("7 / 2 =", 7 / 2)
    print("7 // 2 =", 7 // 2)
    print("-7 // 2 =", -7 // 2)
    print("7 % 3 =", 7 % 3)
    print("divmod(17, 5) =", divmod(17, 5))
    print("2 ** 100 =", 2 ** 100)


def e2():
    print("\nE2")
    share = round(100 / 3, 2)
    paid = share * 3
    print("Each friend pays Rs", f"{share:.2f}")
    print("Total paid: Rs", f"{paid:.2f}")
    print("Missing: Rs", f"{100 - paid:.2f}")


def e3():
    from decimal import Decimal, ROUND_HALF_UP
    paisa = Decimal("0.01")
    bill = Decimal("1000")
    tax_rate = Decimal("0.16")
    tip_rate = Decimal("0.10")  # 10% tip, as in the lab example

    after_tax = bill * (Decimal("1") + tax_rate)
    final_total = (after_tax * (Decimal("1") + tip_rate)).quantize(
        paisa, rounding=ROUND_HALF_UP
    )
    print("\nE3")
    print("After 16% sales tax: Rs", f"{after_tax:.2f}")
    print("After adding 10% tip: Rs", f"{final_total:.2f}")


def e4():
    from decimal import Decimal
    print("\nE4")
    print('Decimal("0.1") =', Decimal("0.1"))
    print("Decimal(0.1) =", Decimal(0.1))
    print("Explanation: Decimal('0.1') reads the exact decimal digits from text.")
    print("Decimal(0.1) imports the already-approximated binary float value.")


if __name__ == "__main__":
    e1()
    e2()
    e3()
    e4()
