# Part E - Smart Transaction Validator

# taking inputs
while True:
    try:
        amount = float(input("Transaction amount (Rs): "))
        if amount >= 0:
            break
        print("Amount cant be negative")
    except ValueError:
        print("Enter a valid number")

while True:
    category = input("Category (food/travel/electronics/other): ").strip().lower()
    if category in ('food', 'travel', 'electronics', 'other'):
        break
    print("Pick from food, travel, electronics, other")

while True:
    try:
        hour = int(input("Hour of transaction (0-23): "))
        if 0 <= hour <= 23:
            break
        print("Hour must be 0-23")
    except ValueError:
        print("Enter a valid number")

while True:
    try:
        daily_spent = float(input("Amount already spent today (Rs): "))
        if daily_spent >= 0:
            break
        print("Cant be negative")
    except ValueError:
        print("Enter a valid number")

while True:
    vip = input("Is customer VIP? (yes/no): ").strip().lower()
    if vip in ('yes', 'no'):
        is_vip = (vip == 'yes')
        break
    print("Enter yes or no")

# setting limits - vip gets double using ternary
single_limit = 100000 if is_vip else 50000
daily_limit = 200000 if is_vip else 100000
food_limit = 10000 if is_vip else 5000
electronics_limit = 60000 if is_vip else 30000

# checking rules in priority order

decision = ""
reason = ""

# blocking rules first - they override everything
if amount > single_limit:
    decision = "BLOCKED"
    reason = f"Exceeds single transaction limit (Rs {amount:,.0f} > Rs {single_limit:,.0f})"
elif daily_spent + amount > daily_limit:
    decision = "BLOCKED"
    reason = f"Exceeds daily limit (Rs {daily_spent + amount:,.0f} > Rs {daily_limit:,.0f})"

# flagging rules
elif hour < 6 or hour > 23:
    decision = "FLAGGED"
    reason = f"Unusual hour ({hour}:00)"
elif category == 'food' and amount >= food_limit:
    decision = "FLAGGED"
    reason = f"Food purchase exceeds limit (Rs {amount:,.0f} >= Rs {food_limit:,.0f})"
elif category == 'electronics' and amount >= electronics_limit:
    decision = "FLAGGED"
    reason = f"Electronics purchase exceeds limit (Rs {amount:,.0f} >= Rs {electronics_limit:,.0f})"

# if nothing triggered then approve
else:
    decision = "APPROVED"
    reason = "Transaction within all limits"

# output
vip_tag = " [VIP]" if is_vip else ""
print(f"\nTransaction: Rs {amount:,.2f} | {category}{vip_tag} | {hour}:00")
print(f"Daily total if approved: Rs {daily_spent + amount:,.2f}")
print(f"\nDecision: {decision}")
print(f"Reason: {reason}")
