"""
============================================
LEVEL 2: BUILDING BLOCKS
Grades 6-8 | Intermediate Beginner Level
============================================

Welcome to Level 2!
Now that you know the basics, let's build on them with more powerful tools.

In this level, you'll learn to:
- Work with text (strings)
- Store multiple items (lists, tuples)
- Make decisions (if/else)
- Repeat actions (loops)

These are the building blocks for real programs! 🏗️
"""

# ============================================
# 2.1: STRINGS - CREATION & BASICS (Grade 6)
# ============================================
"""
What are Strings?
-----------------
Strings are sequences of characters (text).
You already used them in Level 1, now let's go deeper!

Think of strings like a chain of letters, numbers, and symbols.
Each character has a position (index) starting from 0.

String: "HELLO"
Index:   01234

Important: Indexing starts at 0, not 1!
"""

# Example 1: Creating strings (different ways)
single_quote = 'Hello'
double_quote = "Hello"
triple_quote = """This is a
multi-line
string!"""

print(single_quote)
print(triple_quote)

# Example 2: String indexing (accessing individual characters)
word = "PYTHON"
print("First letter:", word[0])  # P (index 0)
print("Second letter:", word[1])  # Y (index 1)
print("Last letter:", word[5])  # N (index 5)

# Negative indexing (counting from the end)
print("Last letter (negative):", word[-1])  # N
print("Second to last:", word[-2])  # O

# Example 3: String slicing (getting parts of strings)
message = "Hello World"
print("First 5 chars:", message[0:5])  # "Hello"
print("From index 6:", message[6:])  # "World"
print("Up to index 5:", message[:5])  # "Hello"
print("Last 5 chars:", message[-5:])  # "World"

# Example 4: String length
name = "Alexander"
length = len(name)
print(f"{name} has {length} letters")

# Example 5: String concatenation (joining)
first_name = "John"
last_name = "Smith"
full_name = first_name + " " + last_name
print("Full name:", full_name)

# Example 6: String repetition
laugh = "ha" * 5
print(laugh)  # hahahahaha

border = "=" * 30
print(border)
print("Title")
print(border)

# Practice Exercise:
# Create your full name, print the first letter, last letter, and total length!

# ============================================
# 2.2: STRING METHODS (Grade 6-7)
# ============================================
"""
What are String Methods?
------------------------
Methods are functions that belong to strings.
They help you manipulate and work with text.

Syntax: string_variable.method_name()

Think of methods like tools in a toolbox - each one does a specific job!
"""

# Example 1: Changing case
text = "Hello World"
print("Original:", text)
print("Uppercase:", text.upper())  # HELLO WORLD
print("Lowercase:", text.lower())  # hello world
print("Title Case:", text.title())  # Hello World
print("Swap Case:", text.swapcase())  # hELLO wORLD

# Example 2: Removing whitespace
messy = "   Hello World   "
print("Original:", f"'{messy}'")
print("Strip:", f"'{messy.strip()}'")  # Removes from both sides
print("Left strip:", f"'{messy.lstrip()}'")  # Removes from left
print("Right strip:", f"'{messy.rstrip()}'")  # Removes from right

# Example 3: Replacing text
sentence = "I love cats. Cats are great!"
new_sentence = sentence.replace("cats", "dogs")
print(new_sentence)  # I love dogs. Cats are great! (only lowercase replaced)

new_sentence2 = sentence.replace("Cats", "Dogs").replace("cats", "dogs")
print(new_sentence2)  # I love dogs. Dogs are great!

# Example 4: Finding text
message = "Python is awesome"
position = message.find("is")
print(f"'is' found at index:", position)  # 7

position2 = message.find("xyz")
print("'xyz' found at:", position2)  # -1 (means not found)

# Example 5: Checking string content
password = "Secret123"
print("Is alphanumeric?", password.isalnum())  # True (letters + numbers)
print("Is alphabetic?", password.isalpha())  # False (has numbers)
print("Is digit?", password.isdigit())  # False (has letters)

number_str = "12345"
print(f"'{number_str}' is digit?", number_str.isdigit())  # True

# Example 6: Splitting strings
sentence = "I love to code in Python"
words = sentence.split()  # Split by spaces (default)
print("Words:", words)  # ['I', 'love', 'to', 'code', 'in', 'Python']

csv_data = "apple,banana,orange"
fruits = csv_data.split(",")  # Split by comma
print("Fruits:", fruits)  # ['apple', 'banana', 'orange']

# Example 7: Joining strings
words = ["Python", "is", "fun"]
sentence = " ".join(words)
print(sentence)  # Python is fun

csv = ",".join(["apple", "banana", "orange"])
print(csv)  # apple,banana,orange

# Example 8: Checking start/end
filename = "document.pdf"
print("Is PDF?", filename.endswith(".pdf"))  # True
print("Is DOCX?", filename.endswith(".docx"))  # False

url = "https://www.python.org"
print("Is secure?", url.startswith("https"))  # True

# Example 9: Counting occurrences
text = "banana"
count = text.count("a")
print(f"Letter 'a' appears {count} times")  # 3

# Practice Exercise:
# Ask user for a sentence, then:
# - Print it in uppercase
# - Count how many spaces it has
# - Split it into words and print each word

# ============================================
# 2.3: STRING FORMATTING (Grade 7)
# ============================================
"""
What is String Formatting?
--------------------------
Better ways to combine variables and text.

Three methods:
1. %-formatting (old way)
2. .format() method (medium way)
3. f-strings (modern way - BEST!)

We'll focus on f-strings - they're the easiest!
"""

# Example 1: f-strings (formatted string literals)
name = "Alice"
age = 13
grade = 7

# Put 'f' before the string and use {variables} inside
print(f"My name is {name}")
print(f"I am {age} years old")
print(f"{name} is in grade {grade}")

# Example 2: f-strings with expressions
x = 10
y = 5
print(f"{x} + {y} = {x + y}")
print(f"{x} × {y} = {x * y}")

# Example 3: f-strings with formatting
price = 19.99
print(f"Price: ${price}")
print(f"Price: ${price:.2f}")  # 2 decimal places

pi = 3.14159265359
print(f"Pi (2 decimals): {pi:.2f}")  # 3.14
print(f"Pi (4 decimals): {pi:.4f}")  # 3.1416

# Example 4: Alignment and spacing
name1 = "Alice"
name2 = "Bob"
name3 = "Charlotte"

print(f"{name1:>10}")  # Right-align in 10 spaces
print(f"{name2:>10}")
print(f"{name3:>10}")

# Example 5: .format() method (alternative)
template = "Hello, {}! You are {} years old."
message = template.format("Bob", 12)
print(message)

# Example 6: Multi-line formatted strings
student = "Sarah"
math_score = 95
english_score = 88
average = (math_score + english_score) / 2

report = f"""
Student Report Card
==================
Name: {student}
Math Score: {math_score}
English Score: {english_score}
Average: {average:.1f}
"""
print(report)

# Practice Exercise:
# Create a formatted receipt with item name, quantity, price, and total

# ============================================
# 2.4: LISTS - CREATION & BASICS (Grade 6-7)
# ============================================
"""
What are Lists?
---------------
Lists store multiple items in order.
Think of a list like a numbered shopping list or a row of lockers.

Key points:
- Lists are ordered (items stay in the order you put them)
- Lists are mutable (you can change them)
- Lists can contain different types of data
- Lists use square brackets []
"""

# Example 1: Creating lists
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]
mixed = ["hello", 42, 3.14, True]  # Different types!
empty = []

print("Fruits:", fruits)
print("Numbers:", numbers)
print("Mixed:", mixed)

# Example 2: Accessing list items (indexing)
colors = ["red", "green", "blue", "yellow"]
print("First color:", colors[0])  # red
print("Second color:", colors[1])  # green
print("Last color:", colors[-1])  # yellow

# Example 3: List slicing
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print("First 3:", numbers[0:3])  # [0, 1, 2]
print("Middle items:", numbers[3:7])  # [3, 4, 5, 6]
print("Last 3:", numbers[-3:])  # [7, 8, 9]
print("Every other:", numbers[::2])  # [0, 2, 4, 6, 8]

# Example 4: List length
subjects = ["Math", "Science", "English", "History"]
count = len(subjects)
print(f"You have {count} subjects")

# Example 5: Checking if item exists
if "Math" in subjects:
    print("Math is in the list!")

if "Art" not in subjects:
    print("Art is NOT in the list")

# Example 6: Modifying list items
scores = [85, 90, 75, 88]
print("Original scores:", scores)

scores[0] = 95  # Change first score
print("Updated scores:", scores)

# Practice Exercise:
# Create a list of your 5 favorite foods and print the 2nd and 4th items

# ============================================
# 2.5: LIST METHODS (Grade 7)
# ============================================
"""
What are List Methods?
----------------------
Functions that help you modify and work with lists.

Important: Some methods CHANGE the list (mutate it),
others just return information without changing it.
"""

# Example 1: append() - Add item to end
fruits = ["apple", "banana"]
print("Original:", fruits)

fruits.append("orange")
print("After append:", fruits)  # ['apple', 'banana', 'orange']

# Example 2: insert() - Add item at specific position
fruits.insert(1, "mango")  # Insert at index 1
print("After insert:", fruits)  # ['apple', 'mango', 'banana', 'orange']

# Example 3: remove() - Remove specific item
fruits.remove("banana")
print("After remove:", fruits)  # ['apple', 'mango', 'orange']

# Example 4: pop() - Remove and return item by index
shopping_list = ["milk", "bread", "eggs", "cheese"]
print("Original:", shopping_list)

removed_item = shopping_list.pop()  # Removes last item
print("Removed:", removed_item)  # cheese
print("Now:", shopping_list)  # ['milk', 'bread', 'eggs']

removed_item2 = shopping_list.pop(0)  # Remove first item
print("Removed:", removed_item2)  # milk
print("Now:", shopping_list)  # ['bread', 'eggs']

# Example 5: sort() - Sort the list
numbers = [5, 2, 8, 1, 9]
print("Unsorted:", numbers)
numbers.sort()
print("Sorted:", numbers)  # [1, 2, 5, 8, 9]

numbers.sort(reverse=True)  # Sort descending
print("Reverse sorted:", numbers)  # [9, 8, 5, 2, 1]

# Example 6: reverse() - Reverse the order
letters = ['a', 'b', 'c', 'd']
letters.reverse()
print("Reversed:", letters)  # ['d', 'c', 'b', 'a']

# Example 7: count() - Count occurrences
numbers = [1, 2, 2, 3, 2, 4, 2]
count = numbers.count(2)
print(f"The number 2 appears {count} times")  # 4

# Example 8: index() - Find position of item
fruits = ["apple", "banana", "orange", "banana"]
position = fruits.index("banana")
print(f"'banana' first appears at index {position}")  # 1

# Example 9: extend() - Add multiple items
list1 = [1, 2, 3]
list2 = [4, 5, 6]
list1.extend(list2)
print("Extended list:", list1)  # [1, 2, 3, 4, 5, 6]

# Example 10: clear() - Remove all items
temp_list = [1, 2, 3, 4, 5]
temp_list.clear()
print("Cleared list:", temp_list)  # []

# Example 11: copy() - Create a copy of the list
original = [1, 2, 3]
duplicate = original.copy()
duplicate.append(4)
print("Original:", original)  # [1, 2, 3]
print("Duplicate:", duplicate)  # [1, 2, 3, 4]

# Practice Exercise:
# Create a to-do list, add tasks, remove completed ones, sort them

# ============================================
# 2.6: TUPLES (Grade 7)
# ============================================
"""
What are Tuples?
----------------
Tuples are like lists, but IMMUTABLE (can't be changed).
Use tuples when you want data that shouldn't change.

Differences from lists:
- Tuples use parentheses ()
- Tuples cannot be modified after creation
- Tuples are faster than lists
- Good for fixed data like coordinates, RGB colors, dates

Think of tuples like engraved stone - permanent and unchangeable.
"""

# Example 1: Creating tuples
coordinates = (10, 20)
rgb_color = (255, 0, 128)
person = ("Alice", 13, "Grade 7")
single_item = (42,)  # Note the comma! Important for single items

print("Coordinates:", coordinates)
print("Color (RGB):", rgb_color)
print("Person:", person)

# Example 2: Accessing tuple items
point = (5, 10, 15)
print("X:", point[0])  # 5
print("Y:", point[1])  # 10
print("Z:", point[2])  # 15

# Example 3: Tuple unpacking (assigning to multiple variables)
student = ("Bob", 14, 8)
name, age, grade = student  # Unpack into separate variables
print(f"{name} is {age} years old and in grade {grade}")

# Swapping values using tuples
a = 5
b = 10
print(f"Before swap: a={a}, b={b}")
a, b = b, a  # Swap!
print(f"After swap: a={a}, b={b}")

# Example 4: Tuples with functions (returning multiple values)
def get_student_info():
    return ("Charlie", 12, 95.5)  # Return a tuple

name, age, score = get_student_info()
print(f"{name}, age {age}, scored {score}")

# Example 5: Why tuples are immutable
numbers_list = [1, 2, 3]
numbers_list[0] = 99  # Works! Lists are mutable
print("Modified list:", numbers_list)

numbers_tuple = (1, 2, 3)
# numbers_tuple[0] = 99  # ERROR! Tuples are immutable

# Example 6: Tuple methods (only 2!)
items = (1, 2, 2, 3, 2, 4, 5)
print("Count of 2:", items.count(2))  # 3
print("Index of 3:", items.index(3))  # 3

# Example 7: When to use tuples vs lists
# Use TUPLES for:
days_of_week = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
months = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", 
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")

# Use LISTS for:
shopping_cart = ["milk", "bread"]  # Might add/remove items
high_scores = [100, 95, 88]  # Might change

# Practice Exercise:
# Create a tuple with your birth date (day, month, year) and unpack it

# ============================================
# 2.7: CONDITIONAL STATEMENTS (Grade 6-7)
# ============================================
"""
What are Conditionals?
----------------------
They let your program make decisions!
"IF this is true, THEN do that"

Syntax:
if condition:
    # code to run if condition is True
elif another_condition:
    # code to run if first is False but this is True
else:
    # code to run if all conditions are False

⚠️ IMPORTANT: Indentation matters! Use 4 spaces.
"""

# Example 1: Simple if statement
age = 15
if age >= 13:
    print("You are a teenager!")  # This will run

# Example 2: if-else statement
temperature = 25
if temperature > 30:
    print("It's hot!")
else:
    print("It's not too hot")  # This will run

# Example 3: if-elif-else statement
score = 85

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")  # This will run
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
else:
    print("Grade: F")

# Example 4: Multiple conditions with 'and'
age = 16
has_license = True

if age >= 16 and has_license:
    print("You can drive!")  # Both must be True

# Example 5: Multiple conditions with 'or'
day = "Saturday"
if day == "Saturday" or day == "Sunday":
    print("It's the weekend!")  # Either can be True

# Example 6: Negation with 'not'
is_raining = False
if not is_raining:
    print("No umbrella needed!")  # This will run

# Example 7: Nested conditionals
age = 12
has_ticket = True

if age < 18:
    if has_ticket:
        print("Child admission with ticket")  # This will run
    else:
        print("Please buy a ticket")
else:
    print("Adult admission")

# Example 8: Checking membership
fruits = ["apple", "banana", "orange"]
if "banana" in fruits:
    print("We have bananas!")

# Example 9: Comparing numbers
x = 10
y = 20

if x < y:
    print(f"{x} is less than {y}")
if x != y:
    print(f"{x} is not equal to {y}")

# Example 10: Complex real-world example
username = "alice123"
password = "secret"
age = 14

if len(username) == 0:
    print("Username cannot be empty!")
elif len(password) < 6:
    print("Password too short!")
elif age < 13:
    print("You must be 13 or older")
else:
    print("Account created successfully!")  # This runs

# Practice Exercise:
# Create a program that asks for a number and tells if it's
# positive, negative, or zero

# ============================================
# 2.8: COMPARISON & LOGICAL OPERATORS (Grade 7)
# ============================================
"""
Comparison Operators (comparing values):
==  Equal to
!=  Not equal to
>   Greater than
<   Less than
>=  Greater than or equal to
<=  Less than or equal to

Logical Operators (combining conditions):
and  Both must be True
or   At least one must be True
not  Reverses True/False
"""

# Example 1: Comparison operators
x = 10
y = 5

print(f"{x} == {y}:", x == y)  # False
print(f"{x} != {y}:", x != y)  # True
print(f"{x} > {y}:", x > y)  # True
print(f"{x} < {y}:", x < y)  # False
print(f"{x} >= {y}:", x >= y)  # True
print(f"{x} <= {y}:", x <= y)  # False

# Example 2: 'and' operator (both must be True)
print("\n'and' operator:")
print("True and True:", True and True)  # True
print("True and False:", True and False)  # False
print("False and False:", False and False)  # False

age = 15
has_permission = True
print(f"Can go to party: {age >= 13 and has_permission}")  # True

# Example 3: 'or' operator (at least one must be True)
print("\n'or' operator:")
print("True or True:", True or True)  # True
print("True or False:", True or False)  # True
print("False or False:", False or False)  # False

is_weekend = True
is_holiday = False
print(f"Can sleep in: {is_weekend or is_holiday}")  # True

# Example 4: 'not' operator (reverses result)
print("\n'not' operator:")
print("not True:", not True)  # False
print("not False:", not False)  # True

is_raining = True
print(f"Need umbrella: {is_raining}")  # True
print(f"Don't need umbrella: {not is_raining}")  # False

# Example 5: Combining operators
age = 16
has_license = True
has_car = False
is_insured = True

# Complex condition
can_drive_alone = age >= 16 and has_license and (has_car or is_insured)
print(f"Can drive alone: {can_drive_alone}")

# Example 6: Order of operations
# not > and > or
result = not False and True or False
print("not False and True or False:", result)  # True

# Use parentheses for clarity!
result2 = (not False) and (True or False)
print("With parentheses:", result2)  # True

# Practice Exercise:
# Create an eligibility checker for a club that requires:
# - Age between 10 and 18, AND
# - Has paid membership fee OR has a scholarship

# ============================================
# 2.9: WHILE LOOPS (Grade 7)
# ============================================
"""
What are While Loops?
---------------------
Repeat code as long as a condition is True.
"WHILE this is true, keep doing this"

⚠️ WARNING: Make sure the condition eventually becomes False,
or you'll create an infinite loop!

Syntax:
while condition:
    # code to repeat
    # (usually changes something to make condition False eventually)
"""

# Example 1: Basic countdown
count = 5
while count > 0:
    print(count)
    count -= 1  # IMPORTANT: Must change count!
print("Blast off! 🚀")

# Example 2: Simple accumulation
total = 0
number = 1
while number <= 5:
    total = total + number
    print(f"Added {number}, total is now {total}")
    number += 1

# Example 3: User input loop (commented to prevent stopping)
# password = ""
# while password != "secret":
#     password = input("Enter password: ")
#     if password != "secret":
#         print("Wrong password! Try again.")
# print("Access granted!")

# Example 4: Loop with counter
attempts = 0
max_attempts = 3
while attempts < max_attempts:
    print(f"Attempt {attempts + 1} of {max_attempts}")
    attempts += 1

# Example 5: Loop until condition
number = 1
while number < 100:
    number = number * 2
    print(number)
# Prints: 2, 4, 8, 16, 32, 64, 128 (stops after 128)

# Example 6: Flag-based loop
found = False
numbers = [3, 7, 2, 9, 15, 4]
index = 0

while index < len(numbers) and not found:
    if numbers[index] > 10:
        print(f"Found number > 10: {numbers[index]}")
        found = True
    index += 1

# Practice Exercise:
# Create a loop that prints even numbers from 2 to 20

# ============================================
# 2.10: FOR LOOPS (Grade 7)
# ============================================
"""
What are For Loops?
-------------------
Repeat code for each item in a sequence.
"FOR each item in this collection, do this"

For loops are better than while loops when you know
exactly how many times to repeat or when working with collections.

Syntax:
for item in sequence:
    # code to repeat for each item
"""

# Example 1: Loop through a list
fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print(f"I like {fruit}")

# Example 2: Loop through a string
word = "PYTHON"
for letter in word:
    print(letter)

# Example 3: Loop with range() - specific number of times
for i in range(5):  # 0, 1, 2, 3, 4
    print(f"Count: {i}")

# Example 4: Range with start and end
for number in range(1, 6):  # 1, 2, 3, 4, 5
    print(number)

# Example 5: Range with step
for number in range(0, 11, 2):  # 0, 2, 4, 6, 8, 10
    print(number, end=" ")
print()

# Example 6: Loop with index
fruits = ["apple", "banana", "orange"]
for i in range(len(fruits)):
    print(f"{i}: {fruits[i]}")

# Example 7: Enumerate (better way to get index and item)
for index, fruit in enumerate(fruits):
    print(f"Position {index}: {fruit}")

# Example 8: Loop with calculations
total = 0
for number in [10, 20, 30, 40, 50]:
    total += number
print(f"Total: {total}")

# Example 9: Nested loops
for i in range(1, 4):  # Outer loop
    for j in range(1, 4):  # Inner loop
        print(f"({i}, {j})", end=" ")
    print()  # New line after each row

# Example 10: Building a list with a loop
squares = []
for number in range(1, 6):
    square = number ** 2
    squares.append(square)
print("Squares:", squares)

# Example 11: Loop through a tuple
coordinates = (10, 20, 30)
for value in coordinates:
    print(value)

# Practice Exercise:
# Use a for loop to create a multiplication table for a number

# ============================================
# 2.11: LOOP CONTROL - BREAK, CONTINUE, PASS (Grade 7-8)
# ============================================
"""
Loop Control Statements:
------------------------
break    - Exit the loop completely
continue - Skip current iteration, go to next
pass     - Do nothing (placeholder)
"""

# Example 1: break - Exit loop early
for number in range(1, 11):
    if number == 5:
        print("Found 5, stopping!")
        break  # Exit the loop
    print(number)
# Prints: 1, 2, 3, 4, then stops

# Example 2: continue - Skip to next iteration
for number in range(1, 11):
    if number % 2 == 0:  # If even
        continue  # Skip even numbers
    print(number)  # Only prints odd numbers

# Example 3: Finding something in a list
numbers = [3, 7, 2, 9, 15, 4]
target = 9

for num in numbers:
    if num == target:
        print(f"Found {target}!")
        break
else:  # 'else' runs if loop completes without break
    print(f"{target} not found")

# Example 4: pass - Placeholder for future code
for i in range(5):
    if i == 3:
        pass  # TODO: Add special handling for 3 later
    print(i)

# Example 5: Real-world validation
# grades = []
# for i in range(5):
#     grade = int(input(f"Enter grade {i+1}: "))
#     if grade < 0 or grade > 100:
#         print("Invalid grade! Skipping...")
#         continue
#     grades.append(grade)

# Practice Exercise:
# Create a loop that finds the first number divisible by both 3 and 5

# ============================================
# LEVEL 2 SUMMARY & PRACTICE
# ============================================
"""
🎉 Congratulations! You've completed Level 2!

What you learned:
✓ Strings - Creating, indexing, slicing
✓ String Methods - upper, lower, split, join, etc.
✓ String Formatting - f-strings
✓ Lists - Creating, accessing, modifying
✓ List Methods - append, remove, sort, etc.
✓ Tuples - Immutable sequences
✓ Conditionals - if, elif, else
✓ Operators - Comparison and logical
✓ While Loops - Repeat while condition is True
✓ For Loops - Iterate through sequences
✓ Loop Control - break, continue, pass

You can now build real programs with decisions and repetition!
"""

# ============================================
# MINI PROJECT IDEAS FOR PRACTICE
# ============================================
"""
PROJECT 1: Number Guessing Game
--------------------------------
Computer picks random number 1-100
User has 7 tries to guess it
Give "higher" or "lower" hints
Count and display attempts

PROJECT 2: To-Do List Manager
------------------------------
Create empty list for tasks
Menu: Add task, View tasks, Remove task, Exit
Use while loop for menu
Use lists to store tasks

PROJECT 3: Grade Calculator
----------------------------
Ask for number of subjects
Use loop to input each grade
Calculate average, highest, lowest
Determine letter grade

PROJECT 4: Word Counter
-----------------------
Ask user for a sentence
Count words, characters, vowels
Find longest word
Display statistics nicely

PROJECT 5: Simple Quiz Game
----------------------------
Create lists for questions and answers
Loop through questions
Keep score
Show results at end with percentage
"""

print("\n" + "="*50)
print("🎓 Level 2 Complete! You're making great progress!")
print("="*50)
print("Ready for Level 3? Open: level3_intermediate.py")
print("="*50)
