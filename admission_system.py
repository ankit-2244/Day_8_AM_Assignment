# Part A - Student Admission Decision System

# taking inputs with validation
while True:
    try:
        entrance_score = float(input("Enter entrance score (0-100): "))
        if 0 <= entrance_score <= 100:
            break
        print("Score must be between 0 and 100")
    except ValueError:
        print("Enter a valid number")

while True:
    try:
        gpa = float(input("Enter GPA (0-10): "))
        if 0 <= gpa <= 10:
            break
        print("GPA must be between 0 and 10")
    except ValueError:
        print("Enter a valid number")

while True:
    has_recommendation = input("Has recommendation letter? (yes/no): ").strip().lower()
    if has_recommendation in ('yes', 'no'):
        break
    print("Please enter yes or no")

while True:
    category = input("Enter category (general/obc/sc_st): ").strip().lower()
    if category in ('general', 'obc', 'sc_st'):
        break
    print("Enter general, obc, or sc_st")

while True:
    try:
        extracurricular_score = float(input("Enter extracurricular score (0-10): "))
        if 0 <= extracurricular_score <= 10:
            break
        print("Score must be between 0 and 10")
    except ValueError:
        print("Enter a valid number")

# merit rule - auto admit with scholarship if score >= 95
if entrance_score >= 95:
    print("\nResult: ADMITTED (Scholarship)")
    print("Reason: Merit rule - entrance score >= 95, auto-admitted with scholarship")
else:
    # calculating bonus points
    bonus = 0
    bonus_msg = ""

    if has_recommendation == 'yes':
        bonus += 5
        bonus_msg += "+5 (recommendation) "

    if extracurricular_score > 8:
        bonus += 3
        bonus_msg += "+3 (extracurricular) "

    effective_score = entrance_score + bonus

    if bonus > 0:
        print(f"\nBonus Applied: {bonus_msg}")
    else:
        print("\nBonus Applied: None")
    print(f"Effective Score: {effective_score}")

    # category wise cutoff
    if category == 'general':
        cutoff = 75
    elif category == 'obc':
        cutoff = 65
    else:
        cutoff = 55

    # checking gpa first
    if gpa < 7.0:
        print(f"\nResult: REJECTED")
        print(f"Reason: GPA too low ({gpa} < 7.0)")
    elif effective_score >= cutoff:
        print(f"\nResult: ADMITTED (Regular)")
        print(f"Reason: Meets {category.upper()} cutoff ({effective_score} >= {cutoff}) and GPA requirement ({gpa} >= 7.0)")
    elif effective_score >= cutoff - 5:
        print(f"\nResult: WAITLISTED")
        print(f"Reason: Score {effective_score} is close to {category.upper()} cutoff {cutoff}")
    else:
        print(f"\nResult: REJECTED")
        print(f"Reason: Effective score {effective_score} below {category.upper()} cutoff {cutoff}")
