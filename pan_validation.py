# Part D - AI Augmented Task: PAN Card Validator

# Prompt I used:
# "Write a Python program that validates an Indian PAN card number format
# using if-else conditions. PAN format: 5 uppercase letters, 4 digits,
# 1 uppercase letter (e.g., ABCDE1234F). The 4th character indicates
# the type of taxpayer."

# ---- AI Generated Code ----

# def validate_pan(pan):
#     if len(pan) != 10:
#         return False, "PAN must be exactly 10 characters"
#     for i in range(5):
#         if not pan[i].isalpha() or not pan[i].isupper():
#             return False, f"Character {i+1} must be an uppercase letter"
#     for i in range(5, 9):
#         if not pan[i].isdigit():
#             return False, f"Character {i+1} must be a digit"
#     if not pan[9].isalpha() or not pan[9].isupper():
#         return False, "Character 10 must be an uppercase letter"
#     taxpayer_types = {
#         'A': 'Association of Persons',
#         'B': 'Body of Individuals',
#         'C': 'Company',
#         'F': 'Firm',
#         'G': 'Government',
#         'H': 'HUF',
#         'L': 'Local Authority',
#         'J': 'Artificial Juridical Person',
#         'P': 'Individual',
#         'T': 'Trust',
#     }
#     fourth_char = pan[3]
#     if fourth_char in taxpayer_types:
#         return True, f"Valid PAN - Type: {taxpayer_types[fourth_char]}"
#     else:
#         return False, f"Invalid taxpayer type '{fourth_char}'"


# ---- My Evaluation ----

# Positions validated correctly? Yes - first 5 letters, next 4 digits, last 1 letter
# Edge cases? Not fully - doesnt handle empty string well, no whitespace stripping
# Approach? Character by character which makes sense since assignment says use if-else
# Pythonic? Could be better - can use string slicing instead of looping each character

# ---- My Improved Version ----

taxpayer_types = {
    'A': 'Association of Persons',
    'B': 'Body of Individuals',
    'C': 'Company',
    'F': 'Firm',
    'G': 'Government',
    'H': 'HUF',
    'L': 'Local Authority',
    'J': 'Artificial Juridical Person',
    'P': 'Individual',
    'T': 'Trust',
}

def validate_pan(pan):
    pan = pan.strip().upper()

    if len(pan) != 10:
        return False, f"PAN must be 10 characters, got {len(pan)}"

    # first 5 should be letters
    if not pan[:5].isalpha():
        return False, "First 5 characters must be letters"

    # next 4 should be digits
    if not pan[5:9].isdigit():
        return False, "Characters 6-9 must be digits"

    # last one should be a letter
    if not pan[9].isalpha():
        return False, "Last character must be a letter"

    # check 4th character for taxpayer type
    if pan[3] not in taxpayer_types:
        return False, f"Invalid taxpayer type '{pan[3]}'"

    return True, f"Valid PAN ({pan}) - Taxpayer type: {taxpayer_types[pan[3]]}"


# main
pan_input = input("Enter PAN number: ").strip()
valid, msg = validate_pan(pan_input)

if valid:
    print(f"VALID: {msg}")
else:
    print(f"INVALID: {msg}")

# quick tests
print("\n--- Testing some cases ---")
test_pans = ["ABCDE1234F", "abcpe1234f", "ABC1234F", "12CDE1234F", "ABCXE1234F"]
for p in test_pans:
    ok, m = validate_pan(p)
    print(f"  {p} -> {m}")
