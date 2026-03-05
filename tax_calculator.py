# ============================================================
# PART B: Indian Income Tax Calculator (New Regime FY 2024-25)
# Day-08 Take-Home Assignment
# ============================================================

def get_annual_income():
    """Get and validate annual income."""
    while True:
        try:
            income = float(input("Enter your annual income (Rs): "))
            if income >= 0:
                return income
            print("Error: Income cannot be negative.")
        except ValueError:
            print("Error: Please enter a valid number.")


def calculate_tax(taxable_income):
    """
    Calculate progressive tax using New Regime FY 2024-25 slabs.
    Returns a list of (slab_label, income_in_slab, rate, tax_for_slab) and total tax.
    """
    slabs = [
        (0,      300000,  0.00, "0 - 3L"),
        (300000, 700000,  0.05, "3L - 7L"),
        (700000, 1000000, 0.10, "7L - 10L"),
        (1000000, 1200000, 0.15, "10L - 12L"),
        (1200000, 1500000, 0.20, "12L - 15L"),
        (1500000, float('inf'), 0.30, "Above 15L"),
    ]

    breakdown = []
    total_tax = 0
    remaining = taxable_income

    for lower, upper, rate, label in slabs:
        if remaining <= 0:
            break

        slab_width = upper - lower
        income_in_slab = min(remaining, slab_width)
        tax_for_slab = income_in_slab * rate

        breakdown.append((label, income_in_slab, rate * 100, tax_for_slab))
        total_tax += tax_for_slab
        remaining -= income_in_slab

    return breakdown, total_tax


def main():
    print("=" * 55)
    print("  INDIAN INCOME TAX CALCULATOR (New Regime FY 2024-25)")
    print("=" * 55)

    gross_income = get_annual_income()

    # Standard deduction
    standard_deduction = 75000
    taxable_income = max(0, gross_income - standard_deduction)

    print(f"\nGross Income       : Rs {gross_income:>12,.2f}")
    print(f"Standard Deduction : Rs {standard_deduction:>12,.2f}")
    print(f"Taxable Income     : Rs {taxable_income:>12,.2f}")

    # Calculate tax
    breakdown, total_tax = calculate_tax(taxable_income)

    # Display slab-wise breakdown
    print("\n" + "-" * 55)
    print(f"{'Income Slab':<15} {'Income in Slab':>15} {'Rate':>8} {'Tax':>12}")
    print("-" * 55)

    for label, income_in_slab, rate, tax in breakdown:
        print(f"{label:<15} Rs {income_in_slab:>12,.2f} {rate:>6.0f}%  Rs {tax:>9,.2f}")

    print("-" * 55)
    print(f"{'Total Tax':<15} {'':>15} {'':>8}  Rs {total_tax:>9,.2f}")

    # Effective tax rate
    if gross_income > 0:
        effective_rate = (total_tax / gross_income) * 100
        print(f"Effective Tax Rate : {effective_rate:.2f}%")
    else:
        print("Effective Tax Rate : 0.00%")

    print("=" * 55)


if __name__ == "__main__":
    main()
