
# ============================================================
# PATTERN-BASED PROGRAMMING QUESTIONS (ALL 35)
# ============================================================


# ===================== SOLID PATTERNS ======================

# 1. Solid Square Pattern
# Problem: Print a solid square of stars of size n.
# Input: n = 4
# Output:
# * * * *
# * * * *
# * * * *
# * * * *

def solid_square(n):
    for i in range(n):
        print("* " * n)


# 2. Solid Rectangle Pattern
# Problem: Print a solid rectangle of m rows and n columns.
# Input: m = 3, n = 5

def solid_rectangle(m, n):
    for i in range(m):
        print("* " * n)


# 3. Right-Angled Triangle (Left-Aligned)
# Problem: Print a left-aligned right-angled triangle.
# Input: n = 5

def left_triangle(n):
    for i in range(1, n + 1):
        print("* " * i)


# 4. Right-Angled Triangle (Right-Aligned)
# Input: n = 5

def right_triangle(n):
    for i in range(1, n + 1):
        print("  " * (n - i) + "* " * i)


# 5. Inverted Triangle (Left-Aligned)
# Input: n = 5

def inverted_left_triangle(n):
    for i in range(n, 0, -1):
        print("* " * i)


# 6. Inverted Triangle (Right-Aligned)
# Input: n = 5

def inverted_right_triangle(n):
    for i in range(n, 0, -1):
        print("  " * (n - i) + "* " * i)


# 7. Centered Pyramid Pattern
# Input: n = 4

def centered_pyramid(n):
    for i in range(1, n + 1):
        print("  " * (n - i) + "* " * (2 * i - 1))


# 8. Diamond Pattern
# Input: n = 3

def diamond(n):
    for i in range(1, n + 1):
        print("  " * (n - i) + "* " * (2 * i - 1))

    for i in range(n - 1, 0, -1):
        print("  " * (n - i) + "* " * (2 * i - 1))


# 9. Butterfly Pattern
# Input: n = 4

def butterfly(n):
    for i in range(1, n + 1):
        print("* " * i + "  " * (2 * (n - i)) + "* " * i)

    for i in range(n - 1, 0, -1):
        print("* " * i + "  " * (2 * (n - i)) + "* " * i)


# 10. Left-Aligned Half Diamond
# Input: n = 4

def left_half_diamond(n):
    for i in range(1, n + 1):
        print("* " * i)

    for i in range(n - 1, 0, -1):
        print("* " * i)


# 11. Right-Aligned Half Diamond
# Input: n = 4

def right_half_diamond(n):
    for i in range(1, n + 1):
        print("  " * (n - i) + "* " * i)

    for i in range(n - 1, 0, -1):
        print("  " * (n - i) + "* " * i)


# 12. Sandglass Pattern
# Input: n = 4

def sandglass(n):
    for i in range(n, 0, -1):
        print("  " * (n - i) + "* " * i)

    for i in range(2, n + 1):
        print("  " * (n - i) + "* " * i)


# 13. Increasing Width Triangle
# Input: n = 5

def increasing_triangle(n):
    for i in range(1, n + 1):
        print("* " * i)


# 14. Decreasing Width Triangle
# Input: n = 5

def decreasing_triangle(n):
    for i in range(n, 0, -1):
        print("* " * i)


# 15. Right-Aligned Hill Pattern
# Input: n = 4

def right_aligned_hill(n):
    for i in range(1, n + 1):
        print("  " * (n - i) + "* " * i)


# ===================== HOLLOW PATTERNS ======================

# 16. Hollow Square Pattern
# Problem: Print a hollow square of stars of size n.
# Input: n = 4

def hollow_square(n):
    for i in range(n):
        for j in range(n):
            if i == 0 or i == n - 1 or j == 0 or j == n - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


# 17. Hollow Rectangle Pattern
# Problem: Print a hollow rectangle of m rows and n columns.
# Input: m = 4, n = 5

def hollow_rectangle(m, n):
    for i in range(m):
        for j in range(n):
            if i == 0 or i == m - 1 or j == 0 or j == n - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


# 18. Hollow Right-Angled Triangle (Left-Aligned)
# Input: n = 5

def hollow_left_triangle(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            if j == 1 or j == i or i == n:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


# 19. Hollow Right-Angled Triangle (Right-Aligned)
# Input: n = 5

def hollow_right_triangle(n):
    for i in range(1, n + 1):
        print("  " * (n - i), end="")

        for j in range(1, i + 1):
            if j == 1 or j == i or i == n:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


# 20. Hollow Inverted Triangle (Left-Aligned)
# Input: n = 5

def hollow_inverted_left(n):
    for i in range(n, 0, -1):
        for j in range(1, i + 1):
            if i == n or j == 1 or j == i:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


# 21. Hollow Inverted Triangle (Right-Aligned)
# Input: n = 5

def hollow_inverted_right(n):
    for i in range(n, 0, -1):
        print("  " * (n - i), end="")

        for j in range(1, i + 1):
            if i == n or j == 1 or j == i:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


# 22. Hollow Pyramid Pattern
# Input: n = 4

def hollow_pyramid(n):
    for i in range(1, n + 1):
        for j in range(1, 2 * n):
            if j == n - i + 1 or j == n + i - 1 or i == n:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


# 23. Hollow Diamond Pattern
# Input: n = 3

def hollow_diamond(n):
    for i in range(1, n + 1):
        for j in range(1, 2 * n):
            if j == n - i + 1 or j == n + i - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()

    for i in range(n - 1, 0, -1):
        for j in range(1, 2 * n):
            if j == n - i + 1 or j == n + i - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


# 24. Hollow Butterfly Pattern
# Input: n = 4

def hollow_butterfly(n):
    for i in range(1, n + 1):
        for j in range(1, 2 * n + 1):
            if j == 1 or j == i or j == 2 * n - i + 1 or j == 2 * n:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()

    for i in range(n, 0, -1):
        for j in range(1, 2 * n + 1):
            if j == 1 or j == i or j == 2 * n - i + 1 or j == 2 * n:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


# 25. Hollow Hourglass Pattern
# Input: n = 5

def hollow_hourglass(n):
    for i in range(n, 0, -1):
        for j in range(1, 2 * n):
            if i == n or j == n - i + 1 or j == n + i - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()

    for i in range(2, n + 1):
        for j in range(1, 2 * n):
            if i == n or j == n - i + 1 or j == n + i - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


# ===================== NUMBER PATTERNS ======================

# 26. Increasing Number Triangle
# Problem: Print numbers from 1 to n in triangle form.
# Input: n = 5

def increasing_number_triangle(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


# 27. Repeating Row Number Triangle
# Input: n = 5

def repeating_row_triangle(n):
    for i in range(1, n + 1):
        for j in range(i):
            print(i, end=" ")
        print()


# 28. Continuous Number Triangle
# Input: n = 4

def continuous_number_triangle(n):
    num = 1
    for i in range(1, n + 1):
        for j in range(i):
            print(num, end=" ")
            num += 1
        print()


# 29. Reverse Row Number Triangle
# Input: n = 5

def reverse_row_triangle(n):
    for i in range(1, n + 1):
        for j in range(i, 0, -1):
            print(j, end=" ")
        print()


# 30. Inverted Number Triangle
# Input: n = 5

def inverted_number_triangle(n):
    for i in range(n, 0, -1):
        for j in range(i, 0, -1):
            print(j, end=" ")
        print()


# 31. Right-Aligned Number Triangle
# Input: n = 5

def right_aligned_number_triangle(n):
    for i in range(1, n + 1):
        print("  " * (n - i), end="")

        for j in range(1, i + 1):
            print(j, end=" ")
        print()


# 32. Pyramid Number Pattern
# Input: n = 4

def pyramid_number_pattern(n):
    for i in range(1, n + 1):
        print("  " * (n - i), end="")

        for j in range(1, i + 1):
            print(j, end=" ")

        for j in range(i - 1, 0, -1):
            print(j, end=" ")

        print()


# 33. Even Number Triangle
# Input: n = 5

def even_number_triangle(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j * 2, end=" ")
        print()


# 34. Odd Number Triangle
# Input: n = 5

def odd_number_triangle(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(2 * j - 1, end=" ")
        print()


# 35. Pascal's Triangle
# Input: n = 5

def pascal_triangle(n):
    for i in range(n):
        num = 1
        print("  " * (n - i - 1), end="")

        for j in range(i + 1):
            print(num, end=" ")
            num = num * (i - j) // (j + 1)

        print()


# ============================================================
# SAMPLE INPUTS / FUNCTION CALLS FOR ALL 35 QUESTIONS
# ============================================================

print("\n1. Solid Square Pattern")
solid_square(4)

print("\n2. Solid Rectangle Pattern")
solid_rectangle(3, 5)

print("\n3. Right-Angled Triangle (Left-Aligned)")
left_triangle(5)

print("\n4. Right-Angled Triangle (Right-Aligned)")
right_triangle(5)

print("\n5. Inverted Triangle (Left-Aligned)")
inverted_left_triangle(5)

print("\n6. Inverted Triangle (Right-Aligned)")
inverted_right_triangle(5)

print("\n7. Centered Pyramid Pattern")
centered_pyramid(4)

print("\n8. Diamond Pattern")
diamond(3)

print("\n9. Butterfly Pattern")
butterfly(4)

print("\n10. Left-Aligned Half Diamond")
left_half_diamond(4)

print("\n11. Right-Aligned Half Diamond")
right_half_diamond(4)

print("\n12. Sandglass Pattern")
sandglass(4)

print("\n13. Increasing Width Triangle")
increasing_triangle(5)

print("\n14. Decreasing Width Triangle")
decreasing_triangle(5)

print("\n15. Right-Aligned Hill Pattern")
right_aligned_hill(4)

print("\n16. Hollow Square Pattern")
hollow_square(4)

print("\n17. Hollow Rectangle Pattern")
hollow_rectangle(4, 5)

print("\n18. Hollow Right-Angled Triangle (Left-Aligned)")
hollow_left_triangle(5)

print("\n19. Hollow Right-Angled Triangle (Right-Aligned)")
hollow_right_triangle(5)

print("\n20. Hollow Inverted Triangle (Left-Aligned)")
hollow_inverted_left(5)

print("\n21. Hollow Inverted Triangle (Right-Aligned)")
hollow_inverted_right(5)

print("\n22. Hollow Pyramid Pattern")
hollow_pyramid(4)

print("\n23. Hollow Diamond Pattern")
hollow_diamond(3)

print("\n24. Hollow Butterfly Pattern")
hollow_butterfly(4)

print("\n25. Hollow Hourglass Pattern")
hollow_hourglass(5)

print("\n26. Increasing Number Triangle")
increasing_number_triangle(5)

print("\n27. Repeating Row Number Triangle")
repeating_row_triangle(5)

print("\n28. Continuous Number Triangle")
continuous_number_triangle(4)

print("\n29. Reverse Row Number Triangle")
reverse_row_triangle(5)

print("\n30. Inverted Number Triangle")
inverted_number_triangle(5)

print("\n31. Right-Aligned Number Triangle")
right_aligned_number_triangle(5)

print("\n32. Pyramid Number Pattern")
pyramid_number_pattern(4)

print("\n33. Even Number Triangle")
even_number_triangle(5)

print("\n34. Odd Number Triangle")
odd_number_triangle(5)

print("\n35. Pascal's Triangle")
pascal_triangle(5)
