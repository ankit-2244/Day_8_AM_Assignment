# Part B - Indian Income Tax Calculator (New Regime FY 2024-25)

# getting income input
while True:
    try:
        income = float(input("Enter your annual income (Rs): "))
        if income >= 0:
            break
        print("Income cant be negative")
    except ValueError:
        print("Enter a valid number")

# standard deduction
standard_deduction = 75000
taxable_income = income - standard_deduction
if taxable_income < 0:
    taxable_income = 0

print(f"\nGross Income       : Rs {income:,.2f}")
print(f"Standard Deduction : Rs {standard_deduction:,.2f}")
print(f"Taxable Income     : Rs {taxable_income:,.2f}")

# tax slabs for new regime
slabs = [
    (300000, 0),       # 0 - 3L at 0%
    (400000, 5),       # 3L - 7L at 5%
    (300000, 10),      # 7L - 10L at 10%
    (200000, 15),      # 10L - 12L at 15%
    (300000, 20),      # 12L - 15L at 20%
]

slab_labels = ["0 - 3L", "3L - 7L", "7L - 10L", "10L - 12L", "12L - 15L", "Above 15L"]

total_tax = 0
remaining = taxable_income
breakdown = []

for i in range(len(slabs)):
    width, rate = slabs[i]
    if remaining <= 0:
        break
    taxable_in_slab = min(remaining, width)
    tax = taxable_in_slab * rate / 100
    breakdown.append((slab_labels[i], taxable_in_slab, rate, tax))
    total_tax += tax
    remaining -= taxable_in_slab

# anything left goes into 30% slab
if remaining > 0:
    tax = remaining * 30 / 100
    breakdown.append((slab_labels[5], remaining, 30, tax))
    total_tax += tax

# printing the breakdown
print(f"\n{'Slab':<15} {'Income':>14} {'Rate':>6} {'Tax':>12}")
print("-" * 50)
for label, amt, rate, tax in breakdown:
    print(f"{label:<15} Rs {amt:>10,.2f} {rate:>4}%  Rs {tax:>9,.2f}")

print("-" * 50)
print(f"Total Tax: Rs {total_tax:,.2f}")

if income > 0:
    effective_rate = (total_tax / income) * 100
    print(f"Effective Tax Rate: {effective_rate:.2f}%")
else:
    print("Effective Tax Rate: 0.00%")
