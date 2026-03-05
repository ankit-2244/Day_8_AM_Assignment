# ============================================================
# PART A: Student Admission Decision System
# Day-08 Take-Home Assignment
# ============================================================

def get_entrance_score():
    """Get and validate entrance score (0-100)."""
    while True:
        try:
            score = float(input("Enter entrance score (0-100): "))
            if 0 <= score <= 100:
                return score
            print("Error: Score must be between 0 and 100.")
        except ValueError:
            print("Error: Please enter a valid number.")


def get_gpa():
    """Get and validate GPA (0-10)."""
    while True:
        try:
            gpa = float(input("Enter GPA (0-10): "))
            if 0 <= gpa <= 10:
                return gpa
            print("Error: GPA must be between 0 and 10.")
        except ValueError:
            print("Error: Please enter a valid number.")


def get_recommendation():
    """Get and validate recommendation status (yes/no)."""
    while True:
        rec = input("Has recommendation letter? (yes/no): ").strip().lower()
        if rec in ('yes', 'no'):
            return rec == 'yes'
        print("Error: Please enter 'yes' or 'no'.")


def get_category():
    """Get and validate category."""
    valid_categories = ('general', 'obc', 'sc_st')
    while True:
        cat = input("Enter category (general/obc/sc_st): ").strip().lower()
        if cat in valid_categories:
            return cat
        print("Error: Please enter 'general', 'obc', or 'sc_st'.")


def get_extracurricular_score():
    """Get and validate extracurricular score (0-10)."""
    while True:
        try:
            score = float(input("Enter extracurricular score (0-10): "))
            if 0 <= score <= 10:
                return score
            print("Error: Score must be between 0 and 10.")
        except ValueError:
            print("Error: Please enter a valid number.")


def get_category_cutoff(category):
    """Return minimum entrance score based on category."""
    cutoffs = {
        'general': 75,
        'obc': 65,
        'sc_st': 55
    }
    return cutoffs[category]


def evaluate_admission(entrance_score, gpa, has_recommendation, category, extracurricular_score):
    """Evaluate student admission based on all criteria."""

    # --- Merit Rule: auto-admit with scholarship ---
    if entrance_score >= 95:
        return "ADMITTED (Scholarship)", "Merit rule: entrance score >= 95 — auto-admitted with scholarship."

    # --- Calculate bonus points ---
    bonus = 0
    bonus_details = []

    if has_recommendation:
        bonus += 5
        bonus_details.append("+5 (recommendation)")

    if extracurricular_score > 8:
        bonus += 3
        bonus_details.append("+3 (extracurricular)")

    effective_score = entrance_score + bonus

    # Print bonus info
    if bonus > 0:
        print(f"Bonus Applied: {' '.join(bonus_details)}")
    else:
        print("Bonus Applied: None")
    print(f"Effective Score: {effective_score}")

    # --- Check GPA requirement ---
    min_gpa = 7.0
    if gpa < min_gpa:
        return "REJECTED", f"GPA too low ({gpa} < {min_gpa})."

    # --- Check category-wise entrance cutoff ---
    cutoff = get_category_cutoff(category)

    if effective_score >= cutoff:
        reason = f"Meets {category.upper()} cutoff ({effective_score} >= {cutoff}) and GPA requirement ({gpa} >= {min_gpa})."
        return "ADMITTED (Regular)", reason
    elif effective_score >= cutoff - 5:
        reason = f"Effective score ({effective_score}) is close to {category.upper()} cutoff ({cutoff}). Placed on waitlist."
        return "WAITLISTED", reason
    else:
        reason = f"Effective score ({effective_score}) below {category.upper()} cutoff ({cutoff})."
        return "REJECTED", reason


def main():
    print("=" * 50)
    print("   STUDENT ADMISSION DECISION SYSTEM")
    print("=" * 50)

    # Gather validated inputs
    entrance_score = get_entrance_score()
    gpa = get_gpa()
    has_recommendation = get_recommendation()
    category = get_category()
    extracurricular_score = get_extracurricular_score()

    print("\n" + "-" * 50)

    # Evaluate and display result
    result, reason = evaluate_admission(
        entrance_score, gpa, has_recommendation, category, extracurricular_score
    )

    print(f"\nResult: {result}")
    print(f"Reason: {reason}")
    print("-" * 50)


if __name__ == "__main__":
    main()
