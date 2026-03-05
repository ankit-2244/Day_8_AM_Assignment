# ============================================================
# PART E: Bonus Challenge — Smart Transaction Validator
# Day-08 Take-Home Assignment
# ============================================================

def get_float(prompt, min_val=0):
    """Get and validate a non-negative float input."""
    while True:
        try:
            val = float(input(prompt))
            if val >= min_val:
                return val
            print(f"Error: Value must be >= {min_val}.")
        except ValueError:
            print("Error: Please enter a valid number.")


def get_category():
    """Get and validate transaction category."""
    valid = ('food', 'travel', 'electronics', 'other')
    while True:
        cat = input("Category (food/travel/electronics/other): ").strip().lower()
        if cat in valid:
            return cat
        print("Error: Choose from food, travel, electronics, or other.")


def get_hour():
    """Get and validate hour (0-23)."""
    while True:
        try:
            h = int(input("Hour of transaction (0-23): "))
            if 0 <= h <= 23:
                return h
            print("Error: Hour must be between 0 and 23.")
        except ValueError:
            print("Error: Please enter a valid integer.")


def get_vip_status():
    """Get VIP flag (yes/no)."""
    while True:
        v = input("Is customer VIP? (yes/no): ").strip().lower()
        if v in ('yes', 'no'):
            return v == 'yes'
        print("Error: Enter 'yes' or 'no'.")


def validate_transaction(amount, category, hour, daily_spent, is_vip):
    """
    Validate a transaction using rule-based fraud detection.

    Rules (in priority order):
      BLOCK  — amount > single-txn limit  OR  daily total exceeds daily limit
      FLAG   — unusual hours (before 6 AM or after 11 PM)
               OR category-specific limits exceeded
      APPROVE — everything else

    VIP flag doubles all limits.
    """
    # --- Base limits ---
    single_txn_limit = 50_000
    daily_limit = 100_000

    category_limits = {
        'food': 5_000,
        'electronics': 30_000,
        'travel': float('inf'),     # no specific limit mentioned
        'other': float('inf'),
    }

    # --- VIP bonus: use ternary operator to double limits ---
    multiplier = 2 if is_vip else 1

    single_txn_limit = single_txn_limit * multiplier
    daily_limit = daily_limit * multiplier
    category_limits = {k: v * multiplier for k, v in category_limits.items()}

    # TODO 1 — BLOCK: single transaction limit
    if amount > single_txn_limit:
        return "BLOCKED", f"Exceeds single transaction limit (Rs {amount:,.0f} > Rs {single_txn_limit:,.0f})"

    # TODO 2 — BLOCK: daily spending limit
    if daily_spent + amount > daily_limit:
        return "BLOCKED", f"Exceeds daily spending limit (Rs {daily_spent + amount:,.0f} > Rs {daily_limit:,.0f})"

    # TODO 3 — FLAG: unusual hours
    if hour < 6 or hour > 23:
        return "FLAGGED", f"Transaction at unusual hour ({hour}:00 — before 6 AM or after 11 PM)"

    # TODO 4 — FLAG: category-specific rules
    cat_limit = category_limits.get(category, float('inf'))
    if amount >= cat_limit:
        return "FLAGGED", f"Exceeds {category} category limit (Rs {amount:,.0f} >= Rs {cat_limit:,.0f})"

    # TODO 5 — APPROVED
    return "APPROVED", "Transaction is within all limits"


def main():
    print("=" * 55)
    print("   SMART TRANSACTION VALIDATOR (Fraud Detection)")
    print("=" * 55)

    amount = get_float("Transaction amount (Rs): ")
    category = get_category()
    hour = get_hour()
    daily_spent = get_float("Amount already spent today (Rs): ")
    is_vip = get_vip_status()

    decision, reason = validate_transaction(amount, category, hour, daily_spent, is_vip)

    vip_label = " [VIP]" if is_vip else ""
    print("\n" + "-" * 55)
    print(f"Transaction : Rs {amount:,.2f} | {category}{vip_label} | {hour}:00")
    print(f"Daily total : Rs {daily_spent + amount:,.2f}")
    print(f"\nDecision    : {decision}")
    print(f"Reason      : {reason}")
    print("-" * 55)


if __name__ == "__main__":
    main()
