"""
============================================
LEVEL 3: INTERMEDIATE CONCEPTS
Grades 8-10 | Intermediate Level
============================================

Welcome to Level 3!
You now have the foundations. Let's build on them with powerful intermediate concepts.

In this level, you'll learn:
- Dictionaries (key-value storage)
- Sets (unique collections)
- Functions (reusable code blocks)
- List comprehensions (elegant loops)
- Advanced string formatting

These concepts will make your code more efficient and professional! 🚀
"""

# ============================================
# 3.1: DICTIONARIES - BASICS (Grade 8)
# ============================================
"""
What are Dictionaries?
----------------------
Dictionaries store data as key-value pairs.
Think of it like a real dictionary: word (key) → definition (value)

Or like a phonebook: name (key) → phone number (value)

Key features:
- Unordered collection of key:value pairs
- Keys must be unique
- Keys must be immutable (strings, numbers, tuples)
- Values can be anything
- Use curly braces {}
"""

# Example 1: Creating dictionaries
student = {
    "name": "Alice",
    "age": 14,
    "grade": 8,
    "gpa": 3.8
}
print("Student:", student)

# Example 2: Accessing values by key
print("Name:", student["name"])
print("Age:", student["age"])

# Example 3: Different types of keys and values
mixed_dict = {
    "text_key": "value",
    42: "number key",
    (1, 2): "tuple key",
    "list_value": [1, 2, 3],
    "dict_value": {"nested": "dictionary"}
}
print("Mixed dict:", mixed_dict)

# Example 4: Adding new key-value pairs
student["city"] = "New York"
print("After adding city:", student)

# Example 5: Modifying values
student["age"] = 15  # Birthday!
print("Age updated:", student["age"])

# Example 6: Removing items
del student["city"]  # Delete a key-value pair
print("After deleting city:", student)

# Example 7: Checking if key exists
if "name" in student:
    print("Name exists!")

if "phone" not in student:
    print("Phone number not in record")

# Example 8: Get method (safer than brackets)
# Using brackets - causes error if key doesn't exist
# print(student["phone"])  # ERROR! KeyError

# Using get() - returns None (or default) if key doesn't exist
phone = student.get("phone")
print("Phone:", phone)  # None

phone = student.get("phone", "Not provided")
print("Phone with default:", phone)  # "Not provided"

# Example 9: Real-world example - Contact book
contacts = {
    "Alice": "555-1234",
    "Bob": "555-5678",
    "Charlie": "555-9012"
}

name = "Alice"
print(f"{name}'s number: {contacts[name]}")

# Practice Exercise:
# Create a dictionary with info about your favorite book
# (title, author, year, genre)

# ============================================
# 3.2: DICTIONARY METHODS (Grade 8)
# ============================================
"""
Dictionary Methods:
-------------------
Useful functions for working with dictionaries
"""

# Example 1: keys() - Get all keys
student = {"name": "Alice", "age": 14, "grade": 8}
keys = student.keys()
print("Keys:", keys)  # dict_keys(['name', 'age', 'grade'])
print("Keys as list:", list(keys))

# Example 2: values() - Get all values
values = student.values()
print("Values:", list(values))

# Example 3: items() - Get key-value pairs
items = student.items()
print("Items:", list(items))  # [('name', 'Alice'), ('age', 14), ('grade', 8)]

# Example 4: Looping through dictionaries
print("\nLooping through keys:")
for key in student:
    print(f"{key}: {student[key]}")

print("\nLooping through key-value pairs:")
for key, value in student.items():
    print(f"{key} → {value}")

# Example 5: update() - Merge dictionaries
student = {"name": "Alice", "age": 14}
additional_info = {"grade": 8, "school": "Lincoln Middle School"}
student.update(additional_info)
print("Updated student:", student)

# Example 6: pop() - Remove and return value
grade = student.pop("grade")
print(f"Removed grade: {grade}")
print("Student now:", student)

# Example 7: popitem() - Remove last item (Python 3.7+)
last_item = student.popitem()
print(f"Removed last item: {last_item}")

# Example 8: clear() - Remove all items
temp_dict = {"a": 1, "b": 2}
temp_dict.clear()
print("Cleared dict:", temp_dict)

# Example 9: copy() - Create a copy
original = {"name": "Alice", "age": 14}
duplicate = original.copy()
duplicate["age"] = 15
print("Original:", original)  # {'name': 'Alice', 'age': 14}
print("Duplicate:", duplicate)  # {'name': 'Alice', 'age': 15}

# Example 10: setdefault() - Get or create with default
inventory = {"apples": 10, "bananas": 5}
apple_count = inventory.setdefault("apples", 0)  # Already exists
orange_count = inventory.setdefault("oranges", 0)  # Doesn't exist, creates it
print("Inventory:", inventory)  # Now has oranges: 0

# Example 11: Real-world example - Counting occurrences
text = "hello world"
letter_count = {}

for letter in text:
    if letter != ' ':
        letter_count[letter] = letter_count.get(letter, 0) + 1

print("Letter frequencies:", letter_count)

# Practice Exercise:
# Create an inventory system with items and quantities
# Practice adding, updating, and removing items

# ============================================
# 3.3: SETS (Grade 8-9)
# ============================================
"""
What are Sets?
--------------
Unordered collections of UNIQUE items.
No duplicates allowed!

Think of sets like:
- A bag of distinct objects
- Members of a club (each person counted once)
- Unique tags on a blog post

Features:
- Unordered (no indexing)
- No duplicates
- Fast membership testing
- Use curly braces {} or set()
"""

# Example 1: Creating sets
fruits = {"apple", "banana", "orange"}
numbers = {1, 2, 3, 4, 5}
empty_set = set()  # Note: {} creates empty dict, not set!

print("Fruits:", fruits)
print("Numbers:", numbers)

# Example 2: Sets remove duplicates automatically
numbers_with_dupes = {1, 2, 2, 3, 3, 3, 4, 5, 5}
print("Set (dupes removed):", numbers_with_dupes)  # {1, 2, 3, 4, 5}

# Example 3: Creating set from list (removes duplicates)
scores = [85, 90, 85, 78, 90, 92, 78]
unique_scores = set(scores)
print("Unique scores:", unique_scores)

# Example 4: Adding items
colors = {"red", "green"}
colors.add("blue")
print("After add:", colors)

# Example 5: Removing items
colors.remove("green")  # Raises error if item doesn't exist
print("After remove:", colors)

colors.discard("yellow")  # Doesn't raise error if item doesn't exist
print("After discard:", colors)

# Example 6: Set operations - Union (combines sets)
set1 = {1, 2, 3}
set2 = {3, 4, 5}
union = set1 | set2  # or set1.union(set2)
print("Union:", union)  # {1, 2, 3, 4, 5}

# Example 7: Set operations - Intersection (common items)
intersection = set1 & set2  # or set1.intersection(set2)
print("Intersection:", intersection)  # {3}

# Example 8: Set operations - Difference (in first, not in second)
difference = set1 - set2  # or set1.difference(set2)
print("Difference:", difference)  # {1, 2}

# Example 9: Set operations - Symmetric difference (in either, not both)
sym_diff = set1 ^ set2  # or set1.symmetric_difference(set2)
print("Symmetric difference:", sym_diff)  # {1, 2, 4, 5}

# Example 10: Checking membership (very fast!)
large_set = set(range(1000000))
print("Is 999999 in set?", 999999 in large_set)  # Very fast!

# Example 11: Real-world example - Finding common interests
alice_hobbies = {"reading", "gaming", "coding", "music"}
bob_hobbies = {"gaming", "sports", "music", "cooking"}

common = alice_hobbies & bob_hobbies
print("Common hobbies:", common)

only_alice = alice_hobbies - bob_hobbies
print("Only Alice likes:", only_alice)

# Practice Exercise:
# Create sets for two students' favorite subjects
# Find common subjects, unique to each, and all subjects combined

# ============================================
# 3.4: FUNCTIONS - BASICS (Grade 8-9)
# ============================================
"""
What are Functions?
-------------------
Reusable blocks of code that perform specific tasks.

Why use functions?
- Avoid repeating code (DRY: Don't Repeat Yourself)
- Organize code into logical chunks
- Make code easier to read and maintain
- Test individual pieces

Syntax:
def function_name(parameters):
    # code to execute
    return result  # optional
"""

# Example 1: Simple function with no parameters
def greet():
    print("Hello, welcome!")
    print("Nice to meet you!")

greet()  # Call the function
greet()  # Can call multiple times

# Example 2: Function with parameters
def greet_person(name):
    print(f"Hello, {name}!")

greet_person("Alice")
greet_person("Bob")

# Example 3: Function with multiple parameters
def add_numbers(a, b):
    result = a + b
    print(f"{a} + {b} = {result}")

add_numbers(5, 3)
add_numbers(10, 20)

# Example 4: Function with return value
def multiply(x, y):
    return x * y

result = multiply(4, 7)
print("Result:", result)

# Can use return value directly
print("Double of 5:", multiply(5, 2))

# Example 5: Multiple return values (returns tuple)
def get_min_max(numbers):
    minimum = min(numbers)
    maximum = max(numbers)
    return minimum, maximum

low, high = get_min_max([5, 2, 8, 1, 9])
print(f"Min: {low}, Max: {high}")

# Example 6: Default parameter values
def power(base, exponent=2):  # exponent defaults to 2
    return base ** exponent

print("3 squared:", power(3))  # Uses default exponent=2
print("2 cubed:", power(2, 3))  # Overrides default

# Example 7: Keyword arguments
def create_profile(name, age, city="Unknown"):
    print(f"Name: {name}, Age: {age}, City: {city}")

create_profile("Alice", 14)  # Positional args
create_profile(name="Bob", age=15, city="NYC")  # Keyword args
create_profile(age=16, name="Charlie")  # Order doesn't matter with keywords

# Example 8: Docstring (function documentation)
def calculate_area(length, width):
    """
    Calculate the area of a rectangle.
    
    Args:
        length: Length of rectangle
        width: Width of rectangle
    
    Returns:
        Area of rectangle
    """
    return length * width

print(calculate_area(5, 3))
print(calculate_area.__doc__)  # Print docstring

# Example 9: Function with conditional logic
def get_grade(score):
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

print("Grade for 85:", get_grade(85))

# Example 10: Real-world example - Temperature converter
def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius"""
    celsius = (fahrenheit - 32) * 5/9
    return celsius

temp_c = 25
temp_f = celsius_to_fahrenheit(temp_c)
print(f"{temp_c}°C = {temp_f}°F")

# Practice Exercise:
# Create a function that calculates the average of a list of numbers

# ============================================
# 3.5: FUNCTIONS - SCOPE (Grade 9)
# ============================================
"""
What is Scope?
--------------
Scope determines where variables can be accessed.

Types of scope:
1. Local - Variables inside a function
2. Global - Variables outside all functions
3. Enclosing - Variables in outer functions (nested functions)
4. Built-in - Python's built-in names

Rule: LEGB (Local → Enclosing → Global → Built-in)
"""

# Example 1: Local vs Global scope
global_var = "I'm global!"

def show_scopes():
    local_var = "I'm local!"
    print(local_var)  # Works - local variable
    print(global_var)  # Works - can read global

show_scopes()
print(global_var)  # Works
# print(local_var)  # ERROR! local_var doesn't exist here

# Example 2: Local variable shadows global
message = "Global message"

def show_message():
    message = "Local message"  # Different variable!
    print("Inside function:", message)

show_message()
print("Outside function:", message)

# Example 3: Modifying global variables
counter = 0

def increment_wrong():
    counter = counter + 1  # ERROR! Can't modify global like this
    
def increment_right():
    global counter  # Declare we're using global counter
    counter = counter + 1

increment_right()
print("Counter:", counter)  # 1

# Example 4: Parameters are local variables
def greet(name):  # 'name' is local to this function
    print(f"Hello, {name}")
    # name only exists inside this function

greet("Alice")
# print(name)  # ERROR! 'name' doesn't exist here

# Example 5: Why scope matters
def calculate():
    result = 100  # Local to calculate()
    return result

def process():
    result = 200  # Different result! Local to process()
    return result

print(calculate())  # 100
print(process())  # 200

# Practice Exercise:
# Experiment with scope by creating functions with local and global variables

# ============================================
# 3.6: LIST COMPREHENSIONS (Grade 9)
# ============================================
"""
What are List Comprehensions?
------------------------------
A concise way to create lists using a single line of code.

Instead of:
    result = []
    for item in sequence:
        result.append(expression)

Use:
    result = [expression for item in sequence]

Benefits:
- More readable (once you learn it)
- Often faster
- Very Pythonic (the Python way!)
"""

# Example 1: Basic list comprehension
# Old way with loop
squares_old = []
for x in range(1, 6):
    squares_old.append(x ** 2)
print("Old way:", squares_old)

# New way with comprehension
squares_new = [x ** 2 for x in range(1, 6)]
print("New way:", squares_new)

# Example 2: Transforming strings
words = ["hello", "world", "python"]
uppercased = [word.upper() for word in words]
print("Uppercased:", uppercased)

# Example 3: Extracting data
students = ["Alice", "Bob", "Charlie", "David"]
lengths = [len(name) for name in students]
print("Name lengths:", lengths)

# Example 4: List comprehension with condition (if)
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = [n for n in numbers if n % 2 == 0]
print("Even numbers:", evens)

# Example 5: Condition with transformation
numbers = [1, 2, 3, 4, 5]
doubled_evens = [n * 2 for n in numbers if n % 2 == 0]
print("Doubled evens:", doubled_evens)

# Example 6: if-else in comprehension
numbers = [1, 2, 3, 4, 5]
labels = ["even" if n % 2 == 0 else "odd" for n in numbers]
print("Labels:", labels)

# Example 7: Nested list comprehension
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [num for row in matrix for num in row]
print("Flattened:", flattened)

# Example 8: Creating tuples in list
coordinates = [(x, y) for x in range(3) for y in range(3)]
print("Coordinates:", coordinates)

# Example 9: Real-world example - Data processing
prices = [19.99, 29.99, 9.99, 49.99]
with_tax = [round(price * 1.08, 2) for price in prices]
print("Prices with tax:", with_tax)

# Example 10: Filtering and transforming
names = ["alice", "bob", "charlie", "david"]
long_names_upper = [name.upper() for name in names if len(name) > 4]
print("Long names (uppercase):", long_names_upper)

# Practice Exercise:
# Given a list of numbers, create a new list with squares of odd numbers only

# ============================================
# 3.7: DICTIONARY & SET COMPREHENSIONS (Grade 9-10)
# ============================================
"""
Just like list comprehensions, but for dictionaries and sets!

Dictionary comprehension: {key: value for item in sequence}
Set comprehension: {expression for item in sequence}
"""

# Example 1: Dictionary comprehension
numbers = [1, 2, 3, 4, 5]
squares_dict = {n: n**2 for n in numbers}
print("Squares dict:", squares_dict)

# Example 2: Creating dict from two lists
names = ["Alice", "Bob", "Charlie"]
ages = [14, 15, 14]
people = {name: age for name, age in zip(names, ages)}
print("People:", people)

# Example 3: Dictionary with condition
scores = {"Alice": 95, "Bob": 67, "Charlie": 88, "David": 72}
passed = {name: score for name, score in scores.items() if score >= 70}
print("Passed:", passed)

# Example 4: Set comprehension
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
unique_squares = {n**2 for n in numbers}
print("Unique squares:", unique_squares)

# Example 5: Set with condition
numbers = range(20)
multiples_of_3 = {n for n in numbers if n % 3 == 0}
print("Multiples of 3:", multiples_of_3)

# Practice Exercise:
# Create a dictionary mapping numbers 1-10 to their cubes

# ============================================
# 3.8: ADVANCED FUNCTION CONCEPTS (Grade 9-10)
# ============================================
"""
Advanced function topics:
- *args (variable positional arguments)
- **kwargs (variable keyword arguments)
- Recursion (function calling itself)
"""

# Example 1: *args - Variable number of positional arguments
def sum_all(*numbers):
    """Sum any number of arguments"""
    total = 0
    for num in numbers:
        total += num
    return total

print(sum_all(1, 2, 3))  # 6
print(sum_all(1, 2, 3, 4, 5))  # 15
print(sum_all(10))  # 10

# Example 2: **kwargs - Variable keyword arguments
def print_info(**kwargs):
    """Print any number of keyword arguments"""
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=14, grade=8)

# Example 3: Combining regular args, *args, and **kwargs
def complex_function(required, *args, **kwargs):
    print(f"Required: {required}")
    print(f"Extra positional: {args}")
    print(f"Extra keyword: {kwargs}")

complex_function("Must have", 1, 2, 3, key1="value1", key2="value2")

# Example 4: Recursion - Factorial
def factorial(n):
    """Calculate n! (factorial)"""
    if n == 0 or n == 1:  # Base case
        return 1
    else:
        return n * factorial(n - 1)  # Recursive case

print("5! =", factorial(5))  # 120

# Example 5: Recursion - Fibonacci
def fibonacci(n):
    """Get nth Fibonacci number"""
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print("Fibonacci numbers:", [fibonacci(i) for i in range(10)])

# Example 6: Recursion - Countdown
def countdown(n):
    if n <= 0:
        print("Blast off!")
    else:
        print(n)
        countdown(n - 1)

countdown(5)

# Practice Exercise:
# Create a recursive function to calculate the sum of numbers from 1 to n

# ============================================
# LEVEL 3 SUMMARY & PRACTICE
# ============================================
"""
🎉 Congratulations! You've completed Level 3!

What you learned:
✓ Dictionaries - Key-value storage and methods
✓ Sets - Unique collections and operations
✓ Functions - Creating reusable code blocks
✓ Parameters & Return Values
✓ Variable Scope (local vs global)
✓ List Comprehensions - Elegant list creation
✓ Dict & Set Comprehensions
✓ Advanced Functions - *args, **kwargs, recursion

You're now writing professional-level Python code!
"""

# ============================================
# MINI PROJECT IDEAS FOR PRACTICE
# ============================================
"""
PROJECT 1: Contact Manager
---------------------------
Use dictionary to store contacts (name: phone)
Functions: add_contact, delete_contact, search_contact
Menu-driven interface
Save and load from file (Level 4)

PROJECT 2: Grade Calculator System
-----------------------------------
Dictionary: student names → list of grades
Functions: add_grade, calculate_average, get_letter_grade
Use comprehensions to process data
Display class statistics

PROJECT 3: Inventory Management
--------------------------------
Dictionary: product → {quantity, price}
Functions: add_product, update_quantity, calculate_value
Track low-stock items using comprehensions
Generate reports

PROJECT 4: Word Frequency Analyzer
-----------------------------------
Read text, count word frequencies (dictionary)
Find most common words
Filter by frequency using comprehensions
Display statistics nicely

PROJECT 5: Simple Calculator with Functions
--------------------------------------------
Functions for each operation
History tracking (list/dict)
Use *args for operations on multiple numbers
Menu-driven interface
"""

print("\n" + "="*50)
print("🎓 Level 3 Complete! You're becoming a Python pro!")
print("="*50)
print("Ready for Level 4? Open: level4_advanced.py")
print("="*50)
