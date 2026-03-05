# Part C - Interview Ready

# ---- Q1: elif vs multiple if ----

# Difference:
# elif creates a chain - once one condition is true, the rest are skipped
# multiple if statements are independent - each one is checked no matter what

# example where they give different output

x = 10

# using multiple if
print("--- Multiple if statements ---")
if x >= 5:
    label = "A"
if x >= 10:
    label = "B"
print(f"x = {x}, label = {label}")     # prints B

# using elif
print("\n--- Using elif ---")
if x >= 5:
    label2 = "A"
elif x >= 10:
    label2 = "B"
print(f"x = {x}, label = {label2}")    # prints A

# Why? with multiple if, both conditions are true so label gets overwritten to B
# with elif, once x>=5 is true the chain stops and x>=10 never runs


# ---- Q2: classify_triangle function ----

def classify_triangle(a, b, c):
    # handle zero or negative sides
    if a <= 0 or b <= 0 or c <= 0:
        return "Not a triangle"

    # triangle inequality - each side must be less than sum of other two
    if a >= b + c or b >= a + c or c >= a + b:
        return "Not a triangle"

    if a == b == c:
        return "Equilateral"
    elif a == b or b == c or a == c:
        return "Isosceles"
    else:
        return "Scalene"

# testing
print("\n--- classify_triangle tests ---")
print(f"(3, 3, 3) = {classify_triangle(3, 3, 3)}")         # Equilateral
print(f"(3, 3, 5) = {classify_triangle(3, 3, 5)}")         # Isosceles
print(f"(3, 4, 5) = {classify_triangle(3, 4, 5)}")         # Scalene
print(f"(1, 2, 3) = {classify_triangle(1, 2, 3)}")         # Not a triangle
print(f"(0, 4, 5) = {classify_triangle(0, 4, 5)}")         # Not a triangle
print(f"(-1, 4, 5) = {classify_triangle(-1, 4, 5)}")       # Not a triangle
print(f"(10, 1, 1) = {classify_triangle(10, 1, 1)}")       # Not a triangle


# ---- Q3: Debug / Analyze ----

# the buggy code:
# score = 85
# if score >= 60:
#     grade = 'D'
# if score >= 70:
#     grade = 'C'
# if score >= 80:
#     grade = 'B'
# if score >= 90:
#     grade = 'A'
# print(grade)

# Bug: it uses separate if statements instead of elif
# since they are all independent, every true condition overwrites grade
# for score=85: first grade becomes D, then C, then B
# it happens to print B which looks correct but the logic is wrong
# for example if we reorder the checks or add side effects it breaks

# the correct fix is to use elif and check from highest first:

print("\n--- Q3: fixed grading ---")
score = 85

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

print(f"score = {score}, grade = {grade}")
