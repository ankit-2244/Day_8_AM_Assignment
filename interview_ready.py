# ============================================================
# PART C: Interview Ready
# Day-08 Take-Home Assignment
# ============================================================


# ────────────────────────────────────────────────────────────
# Q1: Conceptual — elif vs. multiple if statements
# ────────────────────────────────────────────────────────────

"""
EXPLANATION:
-----------
• `elif` is short for "else if". It creates a CHAIN of mutually exclusive
  conditions — once one branch is True the rest are SKIPPED.

• Multiple `if` statements are INDEPENDENT checks — every single `if`
  is evaluated regardless of the previous ones.

EXAMPLE WHERE THEY DIFFER:

    Input:  x = 10

    --- Using multiple if ---
    if x >= 5:
        label = "A"        # True → label = "A"
    if x >= 10:
        label = "B"        # True → label overwritten to "B"

    Output:  label = "B"

    --- Using elif ---
    if x >= 5:
        label = "A"        # True → label = "A", rest SKIPPED
    elif x >= 10:
        label = "B"        # never checked

    Output:  label = "A"

WHY THE DIFFERENCE:
    With multiple `if`, both conditions are checked independently, so the
    second `if` overwrites the result of the first.
    With `elif`, once `x >= 5` is True the chain stops — `x >= 10` is
    never evaluated.
"""

# Live demonstration
def demo_elif_vs_multiple_if():
    x = 10

    # --- Multiple if ---
    if x >= 5:
        label_if = "A"
    if x >= 10:
        label_if = "B"
    print(f"[Multiple if]  x = {x}  →  label = {label_if}")   # B

    # --- elif ---
    if x >= 5:
        label_elif = "A"
    elif x >= 10:
        label_elif = "B"
    print(f"[elif chain ]  x = {x}  →  label = {label_elif}")  # A

    print()
    print("With multiple if, both conditions run independently → label becomes 'B'.")
    print("With elif, the first True branch ('A') stops the chain → label stays 'A'.")


# ────────────────────────────────────────────────────────────
# Q2: Coding — classify_triangle
# ────────────────────────────────────────────────────────────

def classify_triangle(a, b, c):
    """
    Classify a triangle given three side lengths.

    Returns:
        str – one of:
            'Not a triangle'
            'Equilateral'
            'Isosceles'
            'Scalene'
    """
    # Edge case: zero or negative values
    if a <= 0 or b <= 0 or c <= 0:
        return "Not a triangle (sides must be positive)"

    # Triangle inequality: any side must be less than the sum of the other two
    if a >= b + c or b >= a + c or c >= a + b:
        return "Not a triangle"

    # Classification
    if a == b == c:
        return "Equilateral"
    elif a == b or b == c or a == c:
        return "Isosceles"
    else:
        return "Scalene"


def test_classify_triangle():
    """Run several test cases for classify_triangle."""
    test_cases = [
        (3, 3, 3,    "Equilateral"),
        (3, 3, 5,    "Isosceles"),
        (3, 4, 5,    "Scalene"),
        (1, 2, 3,    "Not a triangle"),        # 1 + 2 == 3 → not valid
        (0, 4, 5,    "Not a triangle (sides must be positive)"),
        (-1, 4, 5,   "Not a triangle (sides must be positive)"),
        (10, 1, 1,   "Not a triangle"),        # 10 >= 1+1
    ]
    print("classify_triangle() test results:")
    print("-" * 55)
    for a, b, c, expected in test_cases:
        result = classify_triangle(a, b, c)
        status = "PASS" if result == expected else "FAIL"
        print(f"  ({a}, {b}, {c}) → {result:40s} [{status}]")
    print()


# ────────────────────────────────────────────────────────────
# Q3: Debug / Analyze
# ────────────────────────────────────────────────────────────

"""
BUGGY CODE:

    score = 85

    if score >= 60:
        grade = 'D'
    if score >= 70:
        grade = 'C'
    if score >= 80:
        grade = 'B'
    if score >= 90:
        grade = 'A'

    print(grade)

—————————————————————————————————
WHAT IS THE BUG?
—————————————————————————————————
The code uses SEPARATE if statements instead of an if-elif chain.
Because the conditions are not mutually exclusive, every True condition
overwrites the previous grade.

For score = 85:
  • score >= 60 → grade = 'D'   ✓ (runs)
  • score >= 70 → grade = 'C'   ✓ (runs, overwrites)
  • score >= 80 → grade = 'B'   ✓ (runs, overwrites)
  • score >= 90 → False         (skipped)

Final output: B

The result happens to be correct for 85, but the LOGIC is wrong.
For score = 95 you'd get 'A', which looks right, but the code wastes
checks and the approach is fragile — if someone rearranges the order
or adds a new slab, it may silently break.

The REAL problem is visible for reversed ordering or if you add an
action inside each block (e.g., print) — *all* matching blocks
execute instead of just one.

—————————————————————————————————
CORRECT FIX — use elif (or reversed if-elif):
—————————————————————————————————
"""

def correct_grade(score):
    """Correctly assign grade using elif chain (highest first)."""
    if score >= 90:
        grade = 'A'
    elif score >= 80:
        grade = 'B'
    elif score >= 70:
        grade = 'C'
    elif score >= 60:
        grade = 'D'
    else:
        grade = 'F'
    return grade


def demo_debug_analysis():
    print("Q3 — Debug Analysis Demo")
    print("-" * 40)
    for s in [95, 85, 72, 55]:
        print(f"  score = {s}  →  grade = {correct_grade(s)}")
    print()


# ────────────────────────────────────────────────────────────
# Run all demos
# ────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("   PART C — INTERVIEW READY")
    print("=" * 55)

    print("\n--- Q1: elif vs multiple if ---\n")
    demo_elif_vs_multiple_if()

    print("\n--- Q2: classify_triangle ---\n")
    test_classify_triangle()

    print("\n--- Q3: Debug / Analyze ---\n")
    demo_debug_analysis()
