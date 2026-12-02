A summary of everything learnt in the practice session on 2026-12-02.
Each lesson is a function with a demo at the bottom, so the file runs
without typing any input.

Mistakes cheat sheet
--------------------
1. = assigns, == compares.
2. float(input()), not input(float()).
3. for i in arr gives VALUES; for i in range(len(arr)) gives POSITIONS.
4. A loop needs an iterable: for i in range(n), not for i in n.
5. A function must `return` a value, otherwise it gives back None.
6. Commas in print() add spaces; use f-strings or sep="" to control them.
7. {variable} goes INSIDE the f-string quotes.
8. Use .lower() on input so "Rectangle" and "RECTANGLE" both work.
9. Use math.pi, not pi, after `import math`.
10. Never name your own file math.py, random.py, string.py, etc.
"""

import math


# ---------------------------------------------------------------
# Lesson 1: Reading input and the middle element of a list
# ---------------------------------------------------------------
# input()      -> one string:              "4 9 2 7 1"
# .split()     -> list of strings:         ["4", "9", "2", "7", "1"]
# map(int, ..) -> map object (not a list): converts each item
# list(..)     -> real list you can index: [4, 9, 2, 7, 1]
#
# Real usage:
#   n = int(input())
#   arr = list(map(int, input().split()))
def middle_number(arr):
    n = len(arr)
    return arr[n // 2]  # index n // 2 has equal numbers before and after


# ---------------------------------------------------------------
# Lesson 2: Greeting (print spacing and f-strings)
# ---------------------------------------------------------------
# print("Hello,", name, "!")  -> "Hello, Joan !"  (commas add spaces)
# Use an f-string, or sep="", to control the spaces.
def greeting(name):
    name = name.strip()
    print(f"Hello, {name}!")
    print("Welcome to programming!")


# ---------------------------------------------------------------
# Lesson 3: Username and initials
# ---------------------------------------------------------------
# Brackets matter: (first + last).lower() lowercases everything,
# while first + last.lower() lowercases only the last name.
def username_and_initials(first_name, last_name):
    first_name = first_name.strip()
    last_name = last_name.strip()
    username = (first_name + last_name).lower()
    initials = first_name[0].upper() + last_name[0].upper()
    print(f"Username: {username}")
    print(f"Initials: {initials}")


# ---------------------------------------------------------------
# Lesson 4: Area of a shape (if / elif, case handling, formatting)
# ---------------------------------------------------------------
# Real usage reads each measurement with float(input()).
def area(shape, *measurements):
    shape = shape.strip().lower()  # accepts "Circle", "CIRCLE", ...
    if shape == "rectangle":
        width, height = measurements
        result = width * height
    elif shape == "triangle":
        base, height = measurements
        result = base * height / 2
    elif shape == "circle":
        (radius,) = measurements
        result = math.pi * radius * radius
    else:
        print("Unknown shape")
        return
    print(f"Area: {result:.2f}")  # :.2f -> two decimal places


# ---------------------------------------------------------------
# Lesson 5: Rectangle border (loops, range, string multiplication)
# ---------------------------------------------------------------
# "*" * 5 -> "*****". Rows are counted from 0, so the last row is
# height - 1. Hollow rows have width - 2 spaces between the stars.
def rectangle_border(width, height):
    for row in range(height):
        if row == 0 or row == height - 1 or width == 1:
            print("*" * width)
        else:
            print("*" + " " * (width - 2) + "*")


# ---------------------------------------------------------------
# Lesson 6: Repeat a message n times (range)
# ---------------------------------------------------------------
# n is a number, so loop over range(n), which gives exactly n values.
def repeat_message(n, message):
    for i in range(n):
        print(message)


# ---------------------------------------------------------------
# Lesson 7: BMI (formatting to one decimal place)
# ---------------------------------------------------------------
def bmi(weight, height):
    value = weight / (height * height)
    print(f"BMI: {value:.1f}")


# ---------------------------------------------------------------
# Lesson 8: Four operations (functions must return)
# ---------------------------------------------------------------
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


# ---------------------------------------------------------------
# Demo: runs every lesson with sample values
# ---------------------------------------------------------------
if __name__ == "__main__":
    print("--- Lesson 1: middle number ---")
    print(middle_number([4, 9, 2, 7, 1]))

    print("\n--- Lesson 2: greeting ---")
    greeting("Joan")

    print("\n--- Lesson 3: username and initials ---")
    username_and_initials("Joan", "Andrea")

    print("\n--- Lesson 4: area ---")
    area("Rectangle", 4, 5)
    area("TRIANGLE", 6, 3)
    area("circle", 2)

    print("\n--- Lesson 5: rectangle border ---")
    rectangle_border(6, 4)

    print("\n--- Lesson 6: repeat message ---")
    repeat_message(3, "Hello")

    print("\n--- Lesson 7: BMI ---")
    bmi(70, 1.75)

    print("\n--- Lesson 8: four operations ---")
    print(add(10, 4))
    print(subtract(10, 4))
    print(multiply(10, 4))
    print(divide(10, 4))
