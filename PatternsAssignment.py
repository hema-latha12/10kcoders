
# ==========================================
# PATTERN-BASED PROGRAMMING - ALL 35 QUESTIONS
# ==========================================


# 1. Solid Square Pattern
def solid_square(n):
    for i in range(n):
        print("* " * n)


# 2. Solid Rectangle Pattern
def solid_rectangle(m, n):
    for i in range(m):
        print("* " * n)


# 3. Right-Angled Triangle (Left-Aligned)
def left_triangle(n):
    for i in range(1, n + 1):
        print("* " * i)


# 4. Right-Angled Triangle (Right-Aligned)
def right_triangle(n):
    for i in range(1, n + 1):
        print("  " * (n - i) + "* " * i)


# 5. Inverted Triangle (Left-Aligned)
def inverted_left_triangle(n):
    for i in range(n, 0, -1):
        print("* " * i)


# 6. Inverted Triangle (Right-Aligned)
def inverted_right_triangle(n):
    for i in range(n, 0, -1):
        print("  " * (n - i) + "* " * i)


# 7. Centered Pyramid Pattern
def centered_pyramid(n):
    for i in range(1, n + 1):
        print("  " * (n - i) + "* " * (2 * i - 1))


# 8. Diamond Pattern
def diamond(n):
    for i in range(1, n + 1):
        print("  " * (n - i) + "* " * (2 * i - 1))

    for i in range(n - 1, 0, -1):
        print("  " * (n - i) + "* " * (2 * i - 1))


# 9. Butterfly Pattern
def butterfly(n):
    for i in range(1, n + 1):
        print("* " * i + "  " * (n - i) + "  " * (n - i) + "* " * i)

    for i in range(n - 1, 0, -1):
        print("* " * i + "  " * (n - i) + "  " * (n - i) + "* " * i)


# 10. Left-Aligned Half Diamond
def left_half_diamond(n):
    for i in range(1, n + 1):
        print("* " * i)

    for i in range(n - 1, 0, -1):
        print("* " * i)


# 11. Right-Aligned Half Diamond
def right_half_diamond(n):
    for i in range(1, n + 1):
        print("  " * (n - i) + "* " * i)

    for i in range(n - 1, 0, -1):
        print("  " * (n - i) + "* " * i)


# 12. Sandglass Pattern
def sandglass(n):
    for i in range(n, 0, -1):
        print("  " * (n - i) + "* " * i)

    for i in range(2, n + 1):
        print("  " * (n - i) + "* " * i)


# 13. Increasing Width Triangle
def increasing_triangle(n):
    for i in range(1, n + 1):
        print("* " * i)


# 14. Decreasing Width Triangle
def decreasing_triangle(n):
    for i in range(n, 0, -1):
        print("* " * i)


# 15. Right-Aligned Hill Pattern
def right_aligned_hill(n):
    for i in range(1, n + 1):
        print("  " * (n - i) + "* " * i)


# ==========================================
# HOLLOW PATTERNS (16-25)
# ==========================================

# 16. Hollow Square Pattern
def hollow_square(n):
    for i in range(n):
        for j in range(n):
            if i == 0 or i == n - 1 or j == 0 or j == n - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


# 17. Hollow Rectangle Pattern
def hollow_rectangle(m, n):
    for i in range(m):
        for j in range(n):
            if i == 0 or i == m - 1 or j == 0 or j == n - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


# 18. Hollow Right-Angled Triangle (Left-Aligned)
def hollow_left_triangle(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            if j == 1 or j == i or i == n:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


# 19. Hollow Right-Angled Triangle (Right-Aligned)
def hollow_right_triangle(n):
    for i in range(1, n + 1):
        print("  " * (n - i), end=" ")

        for j in range(1, i + 1):
            if j == 1 or j == i or i == n:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


# 20. Hollow Inverted Triangle (Left-Aligned)
def hollow_inverted_left(n):
    for i in range(n, 0, -1):
        for j in range(1, i + 1):
            if i == n or j == 1 or j == i:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


# 21. Hollow Inverted Triangle (Right-Aligned)
def hollow_inverted_right(n):
    for i in range(n, 0, -1):
        print("  " * (n - i), end=" ")

        for j in range(1, i + 1):
            if i == n or j == 1 or j == i:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


# 22. Hollow Pyramid Pattern
def hollow_pyramid(n):
    for i in range(1, n + 1):
        for j in range(1, 2 * n):
            if j == n - i + 1 or j == n + i - 1 or i == n:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


# 23. Hollow Diamond Pattern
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
def hollow_butterfly(n):
    for i in range(1, n + 1):
        for j in range(1, 2 * n + 1):
            if j == 1 or j == i or j == 2 * n or j == 2 * n - i + 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()

    for i in range(n, 0, -1):
        for j in range(1, 2 * n + 1):
            if j == 1 or j == i or j == 2 * n or j == 2 * n - i + 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


# 25. Hollow Hourglass Pattern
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


# ==========================================
# NUMBER-BASED PATTERNS (26-35)
# ==========================================

# 26. Increasing Number Triangle
def increasing_number_triangle(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


# 27. Repeating Row Number Triangle
def repeating_row_triangle(n):
    for i in range(1, n + 1):
        for j in range(i):
            print(i, end=" ")
        print()


# 28. Continuous Number Triangle
def continuous_number_triangle(n):
    num = 1
    for i in range(1, n + 1):
        for j in range(i):
            print(num, end=" ")
            num += 1
        print()


# 29. Reverse Row Number Triangle
def reverse_row_triangle(n):
    for i in range(1, n + 1):
        for j in range(i, 0, -1):
            print(j, end=" ")
        print()


# 30. Inverted Number Triangle
def inverted_number_triangle(n):
    for i in range(n, 0, -1):
        for j in range(i, 0, -1):
            print(j, end=" ")
        print()


# 31. Right-Aligned Number Triangle
def right_aligned_number_triangle(n):
    for i in range(1, n + 1):
        print("  " * (n - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


# 32. Pyramid Number Pattern
def pyramid_number_pattern(n):
    for i in range(1, n + 1):
        print("  " * (n - i), end="")

        for j in range(1, i + 1):
            print(j, end=" ")

        for j in range(i - 1, 0, -1):
            print(j, end=" ")

        print()


# 33. Even Number Triangle
def even_number_triangle(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j * 2, end=" ")
        print()


# 34. Odd Number Triangle
def odd_number_triangle(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(2 * j - 1, end=" ")
        print()


# 35. Pascal's Triangle
def pascal_triangle(n):
    for i in range(n):
        num = 1

        print("  " * (n - i - 1), end="")

        for j in range(i + 1):
            print(num, end=" ")
            num = num * (i - j) // (j + 1)

        print()


# ==========================================
# CALL ANY PATTERN BELOW TO TEST
# ==========================================

# Example:
# solid_square(4)
# solid_rectangle(3, 5)
# left_triangle(5)
# centered_pyramid(4)
# diamond(3)
# hollow_square(4)
# hollow_pyramid(4)
# increasing_number_triangle(5)
# pascal_triangle(5)

