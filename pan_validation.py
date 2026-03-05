# ============================================================
# PART D: AI-Augmented Task — Indian PAN Card Validator
# Day-08 Take-Home Assignment
# ============================================================

# ────────────────────────────────────────────────────────────
# 1. EXACT PROMPT USED
# ────────────────────────────────────────────────────────────
"""
Prompt sent to Claude:

"Write a Python program that validates an Indian PAN card number format
using if-else conditions.
PAN format: 5 uppercase letters, 4 digits, 1 uppercase letter
(e.g., ABCDE1234F).
The 4th character indicates the type of taxpayer."
"""

# ────────────────────────────────────────────────────────────
# 2. AI-GENERATED CODE (as received)
# ────────────────────────────────────────────────────────────
"""
def validate_pan_ai(pan):
    if len(pan) != 10:
        return False, "PAN must be exactly 10 characters"

    for i in range(5):
        if not pan[i].isalpha() or not pan[i].isupper():
            return False, f"Character {i+1} must be an uppercase letter"

    for i in range(5, 9):
        if not pan[i].isdigit():
            return False, f"Character {i+1} must be a digit"

    if not pan[9].isalpha() or not pan[9].isupper():
        return False, "Character 10 must be an uppercase letter"

    taxpayer_types = {
        'A': 'Association of Persons (AOP)',
        'B': 'Body of Individuals (BOI)',
        'C': 'Company',
        'F': 'Firm',
        'G': 'Government',
        'H': 'HUF (Hindu Undivided Family)',
        'L': 'Local Authority',
        'J': 'Artificial Juridical Person',
        'P': 'Individual (Person)',
        'T': 'Trust (AOP)',
    }

    fourth_char = pan[3]
    if fourth_char in taxpayer_types:
        tp_type = taxpayer_types[fourth_char]
    else:
        return False, f"Invalid taxpayer type code '{fourth_char}'"

    return True, f"Valid PAN — Taxpayer type: {tp_type}"

pan_input = input("Enter PAN: ").strip()
is_valid, message = validate_pan_ai(pan_input)
print(message)
"""

# ────────────────────────────────────────────────────────────
# 3. CRITICAL EVALUATION
# ────────────────────────────────────────────────────────────
"""
Are all positions validated correctly?
  ✔ Yes — positions 1-5 checked for uppercase letters, 6-9 for digits,
    10 for uppercase letter.

Are edge cases handled?
  ✘ Partially. Length is checked, but:
    - Empty string input is not explicitly handled (len check covers it).
    - Whitespace inside the PAN is not stripped.
    - No check for None or non-string input.

Is the approach correct (character-by-character vs regex)?
  ✔ Character-by-character is correct per the assignment requirement
    ("using if-else conditions"). Regex would work but was not asked for.

Is the code Pythonic?
  ✘ Somewhat. Improvements possible:
    - Loop with range(5) is fine but could use slicing for clarity.
    - Returning a tuple (bool, str) is good practice.
    - The taxpayer_types dict is well done.
    - Could use `str.isalpha()` on slices instead of per-character loops.
"""

# ────────────────────────────────────────────────────────────
# 4. IMPROVED VERSION
# ────────────────────────────────────────────────────────────

TAXPAYER_TYPES = {
    'A': 'Association of Persons (AOP)',
    'B': 'Body of Individuals (BOI)',
    'C': 'Company',
    'F': 'Firm',
    'G': 'Government',
    'H': 'HUF (Hindu Undivided Family)',
    'L': 'Local Authority',
    'J': 'Artificial Juridical Person',
    'P': 'Individual (Person)',
    'T': 'Trust (AOP)',
}


def validate_pan(pan: str) -> tuple[bool, str]:
    """
    Validate an Indian PAN card number using if-else conditions.

    PAN format: AAAAA9999A
        Positions 1-5  : uppercase letters
        Position  4    : taxpayer-type code
        Positions 6-9  : digits
        Position 10    : uppercase letter

    Returns (is_valid, message).
    """
    # Edge case: non-string or None
    if not isinstance(pan, str):
        return False, "Input must be a string."

    # Strip surrounding whitespace
    pan = pan.strip().upper()

    # Length check
    if len(pan) != 10:
        return False, f"PAN must be exactly 10 characters (got {len(pan)})."

    # Positions 1-5: uppercase letters
    first_five = pan[:5]
    if not first_five.isalpha():
        return False, f"First 5 characters must be letters — got '{first_five}'."

    # Positions 6-9: digits
    middle_four = pan[5:9]
    if not middle_four.isdigit():
        return False, f"Characters 6-9 must be digits — got '{middle_four}'."

    # Position 10: uppercase letter
    last_char = pan[9]
    if not last_char.isalpha():
        return False, f"10th character must be a letter — got '{last_char}'."

    # Position 4: taxpayer type
    type_code = pan[3]
    if type_code not in TAXPAYER_TYPES:
        return False, f"Invalid taxpayer-type code '{type_code}' at position 4."

    taxpayer_type = TAXPAYER_TYPES[type_code]
    return True, f"Valid PAN ({pan}) — Taxpayer type: {taxpayer_type}"


def main():
    print("=" * 50)
    print("   INDIAN PAN CARD VALIDATOR (Improved)")
    print("=" * 50)

    pan_input = input("Enter PAN number: ").strip()
    is_valid, message = validate_pan(pan_input)
    status = "✔ VALID" if is_valid else "✘ INVALID"
    print(f"\n{status}: {message}")

    # Demo with edge cases
    print("\n--- Edge-case tests ---")
    test_cases = [
        "ABCDE1234F",   # valid — Individual
        "ABCPC1234F",   # valid — Company (C at pos 4)
        "abcde1234f",   # valid after .upper()
        "ABCD1234F",    # too short
        "12CDE1234F",   # digits at start
        "ABCDE12F4F",   # letter in middle
        "",             # empty
    ]
    for tc in test_cases:
        ok, msg = validate_pan(tc)
        print(f"  '{tc}' → {msg}")


if __name__ == "__main__":
    main()
