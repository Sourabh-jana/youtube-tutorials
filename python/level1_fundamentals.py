"""
============================================
LEVEL 1: FUNDAMENTALS
Grades 4-6 | Beginner Level
============================================

Welcome to Level 1! This is where your Python journey begins.
In this level, you'll learn the basic building blocks of programming.

Don't worry if things seem confusing at first - practice makes perfect!
Read every comment, run every example, and experiment on your own.

Let's start! 🚀
"""

# ============================================
# 1.1: INTRODUCTION & COMMENTS (Grade 4)
# ============================================
"""
What are Comments?
------------------
Comments are notes in your code that Python ignores.
They help humans (you and others) understand what the code does.

Think of comments like notes in the margin of a textbook!

Why use comments?
- Explain what your code does
- Remember why you wrote something
- Help others understand your code
- Temporarily disable code for testing
"""

# This is a single-line comment - Python ignores this!

# You can write anything after the # symbol
# Even multiple lines, but each line needs its own #

"""
This is a multi-line comment (called a docstring).
You can write several lines of explanation here.
It uses three quotes at the start and end.
"""

# ============================================
# 1.2: PRINT STATEMENTS & OUTPUT (Grade 4)
# ============================================
"""
What is print()?
----------------
The print() function displays information on the screen.
It's how your program talks to you!

Real-world analogy: Think of print() like a teacher writing on a blackboard.
"""

# Example 1: Basic printing
print("Hello, World!")  # This is the traditional first program!
print("Welcome to Python!")

# Example 2: Printing numbers
print(42)  # Prints a number
print(3.14)  # Prints a decimal number

# Example 3: Printing multiple things
print("My age is:", 12)  # Prints text and a number together
print("Math:", 5 + 3)  # Prints text and the result of addition

# Example 4: Empty lines for spacing
print()  # Prints a blank line
print("Line 1")
print()
print("Line 2")

# Example 5: Special characters
print("Hello\nWorld")  # \n creates a new line
print("Hello\tWorld")  # \t creates a tab space

# Practice Exercise:
# Try printing your name, age, and favorite color!

# ============================================
# 1.3: VARIABLES & ASSIGNMENT (Grade 4-5)
# ============================================
"""
What are Variables?
-------------------
Variables are containers that store data.
Think of them like labeled boxes where you can put things.

Rules for variable names:
- Can contain letters, numbers, and underscores (_)
- Must start with a letter or underscore
- Cannot start with a number
- Cannot use special characters (@, #, !, etc.)
- Cannot be a Python keyword (like print, if, for, etc.)
- Case-sensitive: 'Name' and 'name' are different

Good variable names: age, student_name, score1, total_price
Bad variable names: 1name, my-age, @user, class (keyword)
"""

# Example 1: Creating variables
name = "Alice"  # Text/string variable
age = 12  # Number/integer variable
height = 4.5  # Decimal/float variable

# Example 2: Using variables
print(name)  # Prints: Alice
print("My name is", name)  # Prints: My name is Alice
print("I am", age, "years old")  # Prints: I am 12 years old

# Example 3: Changing variable values
score = 10
print("Initial score:", score)  # Prints: Initial score: 10

score = 20  # Value changed!
print("New score:", score)  # Prints: New score: 20

# Example 4: Multiple assignments
x = 5
y = 10
z = 15
print(x, y, z)  # Prints: 5 10 15

# Example 5: Descriptive variable names (IMPORTANT!)
# Bad: unclear names
a = 100
b = 50
c = a + b  # What are we calculating?

# Good: clear names
test_score = 100
bonus_points = 50
final_score = test_score + bonus_points  # Much clearer!
print("Final score:", final_score)

# Practice Exercise:
# Create variables for your favorite book, movie, and game, then print them!

# ============================================
# 1.4: BASIC DATA TYPES (Grade 5)
# ============================================
"""
What are Data Types?
--------------------
Different kinds of data in Python. Each type serves a purpose.

Main types you'll use:
1. int (integer) - Whole numbers: 42, -7, 0, 1000
2. float - Decimal numbers: 3.14, -0.5, 2.0
3. str (string) - Text: "hello", 'Python', "123"
4. bool (boolean) - True or False (like yes/no)

Think of data types like different subjects in school:
- Math uses numbers (int, float)
- English uses text (str)
- Yes/no questions use boolean (bool)
"""

# Example 1: Integers (whole numbers)
students_count = 25
temperature = -5
year = 2026
print("Students:", students_count)
print("Type:", type(students_count))  # Shows the data type

# Example 2: Floats (decimal numbers)
pi = 3.14159
price = 19.99
weight = 65.5
print("Price: $", price)
print("Type:", type(price))

# Example 3: Strings (text)
greeting = "Hello!"
name = 'Python'  # Single or double quotes both work
message = "I'm learning Python"  # Use double quotes if text has apostrophe
print(greeting, name)
print("Type:", type(greeting))

# Example 4: Booleans (True/False)
is_student = True  # Note: capital T
is_raining = False  # Note: capital F
print("Are you a student?", is_student)
print("Type:", type(is_student))

# Example 5: Checking types
value1 = 42
value2 = 42.0
value3 = "42"

print(value1, "is type:", type(value1))  # int
print(value2, "is type:", type(value2))  # float
print(value3, "is type:", type(value3))  # str

# Example 6: Mixing types in variables
age = 12  # int
height = 5.2  # float
name = "Sarah"  # str
is_tall = True  # bool

print(name, "is", age, "years old and", height, "feet tall")

# Practice Exercise:
# Create one variable of each type and print their types!

# ============================================
# 1.5: BASIC ARITHMETIC OPERATIONS (Grade 4-5)
# ============================================
"""
What are Arithmetic Operations?
--------------------------------
Math operations that Python can perform for you!

Basic operators:
+  Addition
-  Subtraction
*  Multiplication
/  Division
// Floor Division (division without remainder)
%  Modulus (remainder after division)
** Exponentiation (power)

Python follows PEMDAS order:
P - Parentheses ()
E - Exponents **
M - Multiplication *
D - Division /
A - Addition +
S - Subtraction -
"""

# Example 1: Addition & Subtraction
total = 10 + 5
print("10 + 5 =", total)  # 15

difference = 20 - 8
print("20 - 8 =", difference)  # 12

# Example 2: Multiplication & Division
product = 6 * 7
print("6 × 7 =", product)  # 42

quotient = 20 / 4
print("20 ÷ 4 =", quotient)  # 5.0

# Example 3: Floor Division & Modulus
# Floor division gives whole number part
floor_div = 17 // 5
print("17 // 5 =", floor_div)  # 3 (ignores remainder)

# Modulus gives remainder part
remainder = 17 % 5
print("17 % 5 =", remainder)  # 2 (the remainder)

# Real-world example: Dividing candies
total_candies = 17
kids = 5
candies_per_kid = total_candies // kids
leftover_candies = total_candies % kids
print(f"Each kid gets {candies_per_kid} candies, with {leftover_candies} leftover")

# Example 4: Exponentiation (Power)
square = 5 ** 2  # 5 to the power of 2
print("5² =", square)  # 25

cube = 2 ** 3  # 2 to the power of 3
print("2³ =", cube)  # 8

# Example 5: Order of operations
result1 = 2 + 3 * 4  # Multiplication first
print("2 + 3 × 4 =", result1)  # 14 (not 20!)

result2 = (2 + 3) * 4  # Parentheses first
print("(2 + 3) × 4 =", result2)  # 20

# Example 6: Combining operations
age = 12
months = age * 12
days_approx = age * 365
print(f"At {age} years old, you've lived about {months} months or {days_approx} days!")

# Example 7: Updating variables with arithmetic
score = 10
print("Starting score:", score)

score = score + 5  # Add 5 to current value
print("After earning 5 points:", score)

# Shorthand for updating
score += 10  # Same as: score = score + 10
print("After earning 10 more:", score)

score -= 3  # Subtract 3
print("After losing 3 points:", score)

score *= 2  # Multiply by 2
print("After doubling:", score)

# Practice Exercise:
# Calculate your age in months, days, hours, and minutes!

# ============================================
# 1.6: USER INPUT (Grade 5-6)
# ============================================
"""
What is input()?
----------------
The input() function lets your program ask questions
and get answers from the user (you!).

Important: input() ALWAYS returns a string (text),
even if the user types a number!

Think of input() like asking a question and waiting for an answer.
"""

# Example 1: Basic input
# name = input("What is your name? ")
# print("Hello,", name, "!")

# Note: Examples commented out so file can run without stopping
# Uncomment (remove #) to try them yourself!

# Example 2: Input with numbers - WRONG WAY
# age = input("How old are you? ")
# next_year = age + 1  # ERROR! Can't add number to string

# Example 3: Input with numbers - RIGHT WAY
# age = input("How old are you? ")
# age = int(age)  # Convert string to integer
# next_year = age + 1
# print("Next year you'll be", next_year)

# Example 4: Converting input in one line
# age = int(input("How old are you? "))  # Input and convert together
# print("In 10 years, you'll be", age + 10)

# Example 5: Different types of input
# name = input("Name: ")  # String - no conversion needed
# age = int(input("Age: "))  # Integer - convert with int()
# height = float(input("Height in feet: "))  # Decimal - convert with float()

# Example 6: Building a simple program
print("\n=== Simple Profile Builder ===")
# Uncomment below to run:
# student_name = input("Enter your name: ")
# grade = int(input("What grade are you in? "))
# favorite_subject = input("Favorite subject: ")
# 
# print("\n--- Your Profile ---")
# print(f"Name: {student_name}")
# print(f"Grade: {grade}")
# print(f"Favorite Subject: {favorite_subject}")
# print(f"Next year you'll be in grade {grade + 1}!")

# Practice Exercise:
# Create a program that asks for your favorite food, color, and animal,
# then prints a nice message with all three!

# ============================================
# 1.7: TYPE CONVERSION (Grade 6)
# ============================================
"""
What is Type Conversion?
------------------------
Changing data from one type to another.

Common conversions:
- int() - Convert to integer
- float() - Convert to decimal
- str() - Convert to string/text
- bool() - Convert to True/False

Why do we need this?
- input() always gives strings
- Math requires numbers
- Printing requires strings
"""

# Example 1: String to Integer
text_number = "42"
print("Original:", text_number, "Type:", type(text_number))

real_number = int(text_number)
print("Converted:", real_number, "Type:", type(real_number))
print("Can do math now:", real_number + 10)

# Example 2: String to Float
price_text = "19.99"
price = float(price_text)
print("Price:", price)
print("With tax:", price * 1.08)

# Example 3: Number to String
age = 12
age_text = str(age)
message = "I am " + age_text + " years old"  # Can combine strings
print(message)

# Example 4: Automatic vs Manual conversion
# Automatic - print() can handle different types
print("Age:", 12, "Height:", 5.2)  # Works fine

# Manual needed for concatenation (+)
# print("Age: " + 12)  # ERROR! Can't add string and int
print("Age: " + str(12))  # Works! Convert to string first

# Example 5: Float to Int (loses decimal part!)
height = 5.7
height_int = int(height)
print("Original:", height)
print("As integer:", height_int)  # Becomes 5 (not rounded, just cut!)

# Example 6: Checking before converting
value = "123"
if value.isdigit():  # Check if string contains only digits
    number = int(value)
    print("Converted successfully:", number)

# Example 7: Boolean conversions
# Non-zero numbers → True, Zero → False
print(bool(5))  # True
print(bool(0))  # False
print(bool(-3))  # True

# Non-empty strings → True, Empty → False
print(bool("Hello"))  # True
print(bool(""))  # False

# Practice Exercise:
# Ask user for two numbers (as input), convert them to integers,
# then print their sum, difference, and product!

# ============================================
# LEVEL 1 SUMMARY & PRACTICE
# ============================================
"""
🎉 Congratulations! You've completed Level 1!

What you learned:
✓ Comments - Adding notes to your code
✓ Print - Displaying output
✓ Variables - Storing data
✓ Data Types - int, float, str, bool
✓ Arithmetic - +, -, *, /, //, %, **
✓ Input - Getting user information
✓ Type Conversion - Changing data types

These are the foundations of Python!
Everything else builds on these concepts.
"""

# ============================================
# MINI PROJECT IDEAS FOR PRACTICE
# ============================================
"""
Now that you understand the basics, try these mini-projects:

PROJECT 1: Personal Info Card
------------------------------
Ask user for: name, age, city, hobby
Print a nice formatted card with all info
Add calculations: age in months, age in days

PROJECT 2: Simple Calculator
-----------------------------
Ask for two numbers
Print their sum, difference, product, quotient
Also show remainder when dividing

PROJECT 3: Temperature Converter
---------------------------------
Ask for temperature in Celsius
Convert and display in Fahrenheit
Formula: F = (C × 9/5) + 32

PROJECT 4: Shopping Calculator
-------------------------------
Ask for item price and quantity
Calculate subtotal
Add 8% tax
Show final total

PROJECT 5: Age Difference Calculator
-------------------------------------
Ask for your age and friend's age
Calculate and display the difference
Tell who is older and by how much
"""

# ============================================
# COMMON MISTAKES TO AVOID
# ============================================
"""
❌ Mistake 1: Forgetting quotes for strings
Wrong: name = Alice
Right: name = "Alice"

❌ Mistake 2: Mixing up = and ==
= is for assignment: x = 5
== is for comparison: if x == 5

❌ Mistake 3: Not converting input
Wrong: age = input("Age: "); next_year = age + 1
Right: age = int(input("Age: ")); next_year = age + 1

❌ Mistake 4: Inconsistent variable names
Wrong: myAge = 12; print(myage)  # Capital A vs lowercase a
Right: my_age = 12; print(my_age)

❌ Mistake 5: Dividing by zero
Wrong: result = 10 / 0  # ERROR!
Right: Check before dividing or use try-except (Level 4)
"""

# ============================================
# READY FOR LEVEL 2?
# ============================================
"""
Before moving to Level 2, make sure you can:
□ Write comments to explain code
□ Use print() to display different types of data
□ Create and use variables with good names
□ Understand int, float, str, and bool
□ Perform basic math operations
□ Get input from users
□ Convert between different data types

If you can do all these, you're ready for Level 2! 🚀

Next up in Level 2: Strings, Lists, and Conditionals
File: level2_building_blocks.py

Keep practicing and happy coding! 💪
"""

print("\n" + "="*50)
print("🎓 Level 1 Complete! Great job!")
print("="*50)
print("Ready for Level 2? Open: level2_building_blocks.py")
print("="*50)
