
# --------------------------------------------------
# Problem 1: Rectangle area and perimeter
# --------------------------------------------------
# Description:
# This problem calculates the area and perimeter of a rectangle
# using two separate functions. The program validates the inputs
# before calling the functions.
#
# Inputs:
# - width (float)
# - height (float)
#
# Outputs:
# - Area: <value>
# - Perimeter: <value>
#
# Validations:
# - width > 0
# - height > 0
#
# Test cases:
# 1) Normal: width=5, height=3
# 2) Edge case: width=0.1, height=0.1
# 3) Error: width=-2, height=4


def calculate_area(width, height):
    return width * height


def calculate_perimeter(width, height):
    return 2 * (width + height)


width = 5
height = 3

if width > 0 and height > 0:
    area = calculate_area(width, height)
    perimeter = calculate_perimeter(width, height)
    print("Area:", area)
    print("Perimeter:", perimeter)
else:
    print("Error: invalid input")


# --------------------------------------------------
# Problem 2: Grade classifier
# --------------------------------------------------
# Description:
# This problem classifies a numeric grade into a letter category
# using a function that returns a string.
#
# Inputs:
# - score (int or float)
#
# Outputs:
# - Score: <score>
# - Category: <letter>
#
# Validations:
# - 0 <= score <= 100
#
# Test cases:
# 1) Normal: score=85
# 2) Edge case: score=100
# 3) Error: score=120


def classify_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


score = 85

if 0 <= score <= 100:
    category = classify_grade(score)
    print("Score:", score)
    print("Category:", category)
else:
    print("Error: invalid input")


# --------------------------------------------------
# Problem 3: List statistics (min, max, average)
# --------------------------------------------------
# Description:
# This problem receives a list of numbers and returns
# the minimum, maximum and average values.
#
# Inputs:
# - numbers_text (string)
#
# Outputs:
# - Min: <value>
# - Max: <value>
# - Average: <value>
#
# Validations:
# - Input string not empty
# - List not empty
# - All values must be numeric
#
# Test cases:
# 1) Normal: "10,20,30"
# 2) Edge case: "5"
# 3) Error: "10,a,30"


def summarize_numbers(numbers_list):
    return {
        "min": min(numbers_list),
        "max": max(numbers_list),
        "average": sum(numbers_list) / len(numbers_list)
    }


numbers_text = "10,20,30"

if numbers_text.strip() == "":
    print("Error: invalid input")
else:
    parts = numbers_text.split(",")
    numbers = []

    try:
        for value in parts:
            numbers.append(float(value.strip()))

        if len(numbers) == 0:
            print("Error: invalid input")
        else:
            summary = summarize_numbers(numbers)
            print("Min:", summary["min"])
            print("Max:", summary["max"])
            print("Average:", summary["average"])
    except ValueError:
        print("Error: invalid input")


# --------------------------------------------------
# Problem 4: Apply discount to a list (pure function)
# --------------------------------------------------
# Description:
# This problem applies a discount to a list of prices.
# The original list is not modified.
#
# Inputs:
# - prices_text (string)
# - discount_rate (float)
#
# Outputs:
# - Original prices: <list>
# - Discounted prices: <list>
#
# Validations:
# - Prices must be > 0
# - 0 <= discount_rate <= 1
#
# Test cases:
# 1) Normal: "100,200,300", discount_rate=0.1
# 2) Edge case: "50", discount_rate=0
# 3) Error: discount_rate=1.5


def apply_discount(prices_list, discount_rate):
    discounted = []
    for price in prices_list:
        discounted.append(price * (1 - discount_rate))
    return discounted


prices_text = "100,200,300"
discount_rate = 0.1

if prices_text.strip() == "" or not (0 <= discount_rate <= 1):
    print("Error: invalid input")
else:
    try:
        prices = [float(p.strip()) for p in prices_text.split(",")]

        if len(prices) == 0 or any(p <= 0 for p in prices):
            print("Error: invalid input")
        else:
            discounted_prices = apply_discount(prices, discount_rate)
            print("Original prices:", prices)
            print("Discounted prices:", discounted_prices)
    except ValueError:
        print("Error: invalid input")


# --------------------------------------------------
# Problem 5: Greeting function with default parameters
# --------------------------------------------------
# Description:
# This problem builds a greeting message using a name
# and an optional title.
#
# Inputs:
# - name (string)
# - title (string, optional)
#
# Outputs:
# - Greeting: <message>
#
# Validations:
# - name not empty
#
# Test cases:
# 1) Normal: name="Alice", title="Dr."
# 2) Edge case: name="Bob", title=""
# 3) Error: name=""


def greet(name, title=""):
    name = name.strip()
    title = title.strip()

    if title != "":
        full_name = f"{title} {name}"
    else:
        full_name = name

    return f"Hello, {full_name}!"


name = "Alice"
title = "Dr."

if name.strip() == "":
    print("Error: invalid input")
else:
    greeting = greet(name=name, title=title)
    print("Greeting:", greeting)


# --------------------------------------------------
# Problem 6: Factorial function (iterative)
# --------------------------------------------------
# Description:
# This problem calculates the factorial of a number
# using an iterative approach (for loop).
#
# Inputs:
# - n (int)
#
# Outputs:
# - n: <value>
# - Factorial: <value>
#
# Validations:
# - n is an integer
# - n >= 0
# - n <= 20
#
# Test cases:
# 1) Normal: n=5
# 2) Edge case: n=0
# 3) Error: n=-3


def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


n = 5

if not isinstance(n, int) or n < 0 or n > 20:
    print("Error: invalid input")
else:
    fact = factorial(n)
    print("n:", n)
    print("Factorial:", fact)
