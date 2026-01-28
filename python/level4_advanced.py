"""
============================================
LEVEL 4: ADVANCED CONCEPTS
Grades 10-12 | Advanced Level
============================================

Welcome to Level 4 - The Final Level!
You've mastered the fundamentals and intermediate concepts. Now let's explore advanced Python!

In this level, you'll learn:
- Lambda functions (anonymous functions)
- Map, filter, reduce (functional programming)
- Exception handling (error management)
- File I/O (reading/writing files)
- Modules and imports
- Object-Oriented Programming (OOP)
- Decorators and Generators

These are professional-level concepts used in real-world applications! 🎓
"""

# ============================================
# 4.1: LAMBDA FUNCTIONS (Grade 10)
# ============================================
"""
What are Lambda Functions?
--------------------------
Small anonymous (unnamed) functions defined in one line.

Syntax: lambda arguments: expression

Use when:
- Function is simple (one expression)
- Used only once or temporarily
- Passed as argument to another function

Think of lambda as a "throwaway" function for quick tasks.
"""

# Example 1: Regular function vs Lambda
# Regular function
def square(x):
    return x ** 2

print("Regular:", square(5))

# Lambda function
square_lambda = lambda x: x ** 2
print("Lambda:", square_lambda(5))

# Example 2: Lambda with multiple arguments
add = lambda x, y: x + y
print("Sum:", add(3, 7))

multiply = lambda x, y, z: x * y * z
print("Product:", multiply(2, 3, 4))

# Example 3: Lambda in sorting
students = [
    {"name": "Alice", "grade": 85},
    {"name": "Bob", "grade": 92},
    {"name": "Charlie", "grade": 78}
]

# Sort by grade
sorted_students = sorted(students, key=lambda s: s["grade"])
print("Sorted by grade:", sorted_students)

# Example 4: Lambda with conditions
is_even = lambda x: "even" if x % 2 == 0 else "odd"
print("5 is:", is_even(5))
print("8 is:", is_even(8))

# Example 5: When to use lambda vs regular function
# Good use of lambda - simple, one-time use
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print("Squared:", squared)

# Bad use of lambda - too complex
# Better as regular function
# calculate = lambda x, y: x**2 + 2*x*y + y**2  # Hard to read!

# Practice Exercise:
# Create lambda functions for: cube, max of two numbers, string length

# ============================================
# 4.2: MAP, FILTER, REDUCE (Grade 10)
# ============================================
"""
Functional Programming Tools:
-----------------------------
map()    - Apply function to each item
filter() - Keep items that match condition
reduce() - Combine items into single value

These work great with lambda functions!
"""

# Example 1: map() - Transform each item
numbers = [1, 2, 3, 4, 5]

# Square each number
squared = list(map(lambda x: x**2, numbers))
print("Squared:", squared)

# Convert to strings
strings = list(map(str, numbers))
print("As strings:", strings)

# Example 2: map() with multiple iterables
numbers1 = [1, 2, 3]
numbers2 = [10, 20, 30]
sums = list(map(lambda x, y: x + y, numbers1, numbers2))
print("Sums:", sums)

# Example 3: filter() - Keep items matching condition
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Get even numbers
evens = list(filter(lambda x: x % 2 == 0, numbers))
print("Evens:", evens)

# Get numbers > 5
greater_than_5 = list(filter(lambda x: x > 5, numbers))
print("Greater than 5:", greater_than_5)

# Example 4: filter() with strings
words = ["apple", "banana", "kiwi", "orange", "grape"]
long_words = list(filter(lambda w: len(w) > 5, words))
print("Long words:", long_words)

# Example 5: reduce() - Combine all items
from functools import reduce

numbers = [1, 2, 3, 4, 5]

# Sum all numbers
total = reduce(lambda x, y: x + y, numbers)
print("Sum:", total)

# Product of all numbers
product = reduce(lambda x, y: x * y, numbers)
print("Product:", product)

# Find maximum
numbers = [3, 7, 2, 9, 1, 5]
maximum = reduce(lambda x, y: x if x > y else y, numbers)
print("Maximum:", maximum)

# Example 6: Combining map, filter, reduce
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Get sum of squares of even numbers
result = reduce(
    lambda x, y: x + y,
    map(lambda x: x**2, filter(lambda x: x % 2 == 0, numbers))
)
print("Sum of squares of evens:", result)

# Example 7: Real-world example - Processing data
transactions = [
    {"type": "income", "amount": 1000},
    {"type": "expense", "amount": 250},
    {"type": "income", "amount": 500},
    {"type": "expense", "amount": 100},
]

# Get all expenses
expenses = list(filter(lambda t: t["type"] == "expense", transactions))
print("Expenses:", expenses)

# Calculate total expenses
total_expenses = reduce(
    lambda x, y: x + y,
    map(lambda t: t["amount"], expenses)
)
print("Total expenses:", total_expenses)

# Practice Exercise:
# Use map/filter/reduce to process a list of student scores

# ============================================
# 4.3: EXCEPTION HANDLING (Grade 10-11)
# ============================================
"""
What is Exception Handling?
---------------------------
Managing errors gracefully instead of crashing.

try:     # Code that might cause an error
except:  # What to do if error occurs
else:    # Runs if no error
finally: # Always runs (cleanup)

Common exceptions:
- ValueError: Invalid value
- TypeError: Wrong type
- ZeroDivisionError: Division by zero
- FileNotFoundError: File doesn't exist
- KeyError: Dictionary key doesn't exist
- IndexError: List index out of range
"""

# Example 1: Basic try-except
try:
    number = int("abc")  # This will cause ValueError
    print("Converted:", number)
except ValueError:
    print("Error: Cannot convert 'abc' to integer")

# Example 2: Multiple except blocks
try:
    numbers = [1, 2, 3]
    print(numbers[10])  # IndexError
except ValueError:
    print("Value error occurred")
except IndexError:
    print("Index out of range!")  # This will run
except TypeError:
    print("Type error occurred")

# Example 3: Catching any exception
try:
    result = 10 / 0  # ZeroDivisionError
except Exception as e:
    print(f"An error occurred: {e}")

# Example 4: else clause (runs if no error)
try:
    result = 10 / 2
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print(f"Division successful: {result}")  # This runs

# Example 5: finally clause (always runs)
try:
    file = open("test.txt", "r")
    content = file.read()
except FileNotFoundError:
    print("File not found")
finally:
    print("This always runs (cleanup)")
    # file.close() would go here if file existed

# Example 6: Raising exceptions
def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative!")
    if age > 150:
        raise ValueError("Age seems unrealistic!")
    return True

try:
    check_age(-5)
except ValueError as e:
    print(f"Error: {e}")

# Example 7: Custom exception handling for user input
def get_positive_number():
    while True:
        try:
            number = int(input("Enter a positive number: "))
            if number <= 0:
                raise ValueError("Number must be positive")
            return number
        except ValueError as e:
            print(f"Invalid input: {e}. Try again.")

# Uncomment to test:
# result = get_positive_number()
# print(f"You entered: {result}")

# Example 8: Real-world example - Safe division
def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Error: Division by zero")
        return None
    except TypeError:
        print("Error: Invalid types for division")
        return None
    else:
        return result

print("10 / 2 =", safe_divide(10, 2))
print("10 / 0 =", safe_divide(10, 0))
print("10 / 'a' =", safe_divide(10, "a"))

# Practice Exercise:
# Create a calculator function with proper exception handling

# ============================================
# 4.4: FILE OPERATIONS - READING (Grade 10-11)
# ============================================
"""
What is File I/O?
-----------------
Reading from and writing to files.

File modes:
'r'  - Read (default)
'w'  - Write (overwrites)
'a'  - Append (adds to end)
'r+' - Read and write
'x'  - Create new file (fails if exists)

Always close files after use, or use 'with' statement!
"""

# Example 1: Writing to a file
with open("example.txt", "w") as file:
    file.write("Hello, World!\n")
    file.write("This is a test file.\n")
    file.write("Python is awesome!\n")
print("File created: example.txt")

# Example 2: Reading entire file
with open("example.txt", "r") as file:
    content = file.read()
    print("File contents:")
    print(content)

# Example 3: Reading line by line
with open("example.txt", "r") as file:
    print("\nReading line by line:")
    for line in file:
        print(line.strip())  # strip() removes newline

# Example 4: Reading all lines into list
with open("example.txt", "r") as file:
    lines = file.readlines()
    print("\nAll lines as list:")
    print(lines)

# Example 5: Appending to file
with open("example.txt", "a") as file:
    file.write("This line was appended.\n")

# Read to confirm
with open("example.txt", "r") as file:
    print("\nAfter appending:")
    print(file.read())

# Example 6: Writing multiple lines
lines = ["Line 1\n", "Line 2\n", "Line 3\n"]
with open("multi_line.txt", "w") as file:
    file.writelines(lines)

# Example 7: Safe file reading with exception handling
def read_file_safe(filename):
    try:
        with open(filename, "r") as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
        return None
    except PermissionError:
        print(f"Error: No permission to read '{filename}'")
        return None

content = read_file_safe("example.txt")
if content:
    print("\nFile read successfully")

# Example 8: Processing CSV-style data
with open("data.csv", "w") as file:
    file.write("Name,Age,Grade\n")
    file.write("Alice,14,8\n")
    file.write("Bob,15,9\n")
    file.write("Charlie,14,8\n")

# Read and parse CSV
with open("data.csv", "r") as file:
    lines = file.readlines()
    header = lines[0].strip().split(",")
    print("\nCSV Data:")
    for line in lines[1:]:
        values = line.strip().split(",")
        student = dict(zip(header, values))
        print(student)

# Example 9: Counting words in file
with open("example.txt", "r") as file:
    content = file.read()
    words = content.split()
    word_count = len(words)
    print(f"\nWord count: {word_count}")

# Example 10: Real-world - Log file
def log_message(message):
    """Append message to log file with timestamp"""
    from datetime import datetime
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("app.log", "a") as file:
        file.write(f"[{timestamp}] {message}\n")

log_message("Application started")
log_message("User logged in")
log_message("Data processed successfully")

print("\nLog file created: app.log")

# Practice Exercise:
# Create a program that reads a file, counts vowels, and writes results to new file

# ============================================
# 4.5: MODULES & IMPORTS (Grade 10-11)
# ============================================
"""
What are Modules?
-----------------
Files containing Python code that you can reuse.

Types:
1. Built-in modules (come with Python)
2. External modules (install with pip)
3. Your own modules (files you create)

Import methods:
- import module
- from module import function
- import module as alias
- from module import *  (not recommended)
"""

# Example 1: Importing entire module
import math
print("Pi:", math.pi)
print("Square root of 16:", math.sqrt(16))
print("5 factorial:", math.factorial(5))

# Example 2: Importing specific items
from math import pi, sqrt, ceil, floor
print("\nUsing imported items directly:")
print("Pi:", pi)
print("Square root:", sqrt(25))
print("Ceiling of 3.2:", ceil(3.2))
print("Floor of 3.8:", floor(3.8))

# Example 3: Import with alias
import datetime as dt
now = dt.datetime.now()
print("\nCurrent time:", now)

# Example 4: Random module
import random
print("\nRandom examples:")
print("Random float [0, 1):", random.random())
print("Random int [1, 10]:", random.randint(1, 10))
print("Random choice:", random.choice(["apple", "banana", "orange"]))

# Shuffle a list
cards = ["A", "K", "Q", "J", "10"]
random.shuffle(cards)
print("Shuffled cards:", cards)

# Example 5: OS module (operating system)
import os
print("\nCurrent directory:", os.getcwd())
# print("Directory contents:", os.listdir("."))

# Example 6: JSON module (working with JSON data)
import json

# Python dict to JSON
student = {"name": "Alice", "age": 14, "grades": [85, 90, 92]}
json_string = json.dumps(student)
print("\nJSON string:", json_string)

# JSON to Python dict
json_data = '{"name": "Bob", "age": 15}'
student2 = json.loads(json_data)
print("Parsed JSON:", student2)

# Example 7: Collections module
from collections import Counter, defaultdict

# Counter - count occurrences
letters = "mississippi"
letter_counts = Counter(letters)
print("\nLetter counts:", letter_counts)
print("Most common:", letter_counts.most_common(2))

# defaultdict - dict with default values
scores = defaultdict(int)  # Defaults to 0
scores["Alice"] += 10
scores["Bob"] += 5
print("Scores:", dict(scores))

# Example 8: Creating your own module
# Create a file named: my_utilities.py
module_code = '''
def greet(name):
    """Greet a person"""
    return f"Hello, {name}!"

def add(a, b):
    """Add two numbers"""
    return a + b

PI = 3.14159
'''

with open("my_utilities.py", "w") as f:
    f.write(module_code)

# Now import and use it
import my_utilities
print("\nUsing custom module:")
print(my_utilities.greet("Alice"))
print("Sum:", my_utilities.add(5, 3))
print("Custom PI:", my_utilities.PI)

# Practice Exercise:
# Create your own module with math utilities (area, volume calculations)

# ============================================
# 4.6: OBJECT-ORIENTED PROGRAMMING - BASICS (Grade 11)
# ============================================
"""
What is OOP?
------------
Programming paradigm based on "objects" that contain data and code.

Key concepts:
- Class: Blueprint for creating objects
- Object: Instance of a class
- Attribute: Data stored in object
- Method: Function that belongs to object

Think of a class like a cookie cutter, and objects like the cookies!
"""

# Example 1: Creating a simple class
class Dog:
    """A simple dog class"""
    
    # Constructor - runs when object is created
    def __init__(self, name, age):
        self.name = name  # Attribute
        self.age = age    # Attribute
    
    # Method
    def bark(self):
        return f"{self.name} says Woof!"
    
    # Method
    def description(self):
        return f"{self.name} is {self.age} years old"

# Creating objects (instances)
dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)

print(dog1.bark())
print(dog2.description())

# Example 2: Class with more functionality
class BankAccount:
    """A simple bank account"""
    
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return f"Deposited ${amount}. New balance: ${self.balance}"
        return "Invalid deposit amount"
    
    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient funds"
        if amount > 0:
            self.balance -= amount
            return f"Withdrew ${amount}. New balance: ${self.balance}"
        return "Invalid withdrawal amount"
    
    def get_balance(self):
        return f"{self.owner}'s balance: ${self.balance}"

# Using the class
account = BankAccount("Alice", 1000)
print(account.get_balance())
print(account.deposit(500))
print(account.withdraw(200))
print(account.get_balance())

# Example 3: Class attributes (shared by all instances)
class Student:
    # Class attribute
    school_name = "Lincoln High School"
    student_count = 0
    
    def __init__(self, name, grade):
        self.name = name  # Instance attribute
        self.grade = grade
        Student.student_count += 1
    
    def introduction(self):
        return f"I'm {self.name}, grade {self.grade} at {Student.school_name}"

student1 = Student("Alice", 10)
student2 = Student("Bob", 11)

print(student1.introduction())
print(f"Total students: {Student.student_count}")

# Example 4: String representation (__str__ method)
class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
    
    def __str__(self):
        return f"'{self.title}' by {self.author} ({self.year})"

book = Book("1984", "George Orwell", 1949)
print(book)  # Calls __str__ automatically

# Example 5: Real-world example - Rectangle class
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)
    
    def is_square(self):
        return self.width == self.height
    
    def __str__(self):
        return f"Rectangle({self.width}x{self.height})"

rect = Rectangle(5, 10)
print(f"{rect}: Area={rect.area()}, Perimeter={rect.perimeter()}")

# Practice Exercise:
# Create a Circle class with radius, area(), circumference() methods

# ============================================
# 4.7: OOP - INHERITANCE (Grade 11-12)
# ============================================
"""
What is Inheritance?
--------------------
Creating new classes based on existing classes.

Benefits:
- Code reuse
- Organize related classes
- Override/extend functionality

Terminology:
- Parent class (base class, superclass)
- Child class (derived class, subclass)
"""

# Example 1: Basic inheritance
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        return "Some sound"
    
    def description(self):
        return f"I am {self.name}"

class Cat(Animal):  # Cat inherits from Animal
    def speak(self):  # Override parent method
        return "Meow!"

class Dog(Animal):
    def speak(self):
        return "Woof!"

cat = Cat("Whiskers")
dog = Dog("Buddy")

print(cat.description())  # Inherited method
print(cat.speak())        # Overridden method
print(dog.speak())

# Example 2: Using super() to extend parent functionality
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def description(self):
        return f"{self.brand} {self.model}"

class Car(Vehicle):
    def __init__(self, brand, model, doors):
        super().__init__(brand, model)  # Call parent constructor
        self.doors = doors
    
    def description(self):
        parent_desc = super().description()  # Call parent method
        return f"{parent_desc} with {self.doors} doors"

car = Car("Toyota", "Camry", 4)
print(car.description())

# Example 3: Multiple levels of inheritance
class LivingThing:
    def __init__(self, name):
        self.name = name
    
    def breathe(self):
        return f"{self.name} is breathing"

class Animal(LivingThing):
    def move(self):
        return f"{self.name} is moving"

class Bird(Animal):
    def fly(self):
        return f"{self.name} is flying"

bird = Bird("Eagle")
print(bird.breathe())  # From LivingThing
print(bird.move())     # From Animal
print(bird.fly())      # From Bird

# Example 4: Real-world example - Employee hierarchy
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    
    def get_details(self):
        return f"Employee: {self.name}, Salary: ${self.salary}"

class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department
        self.employees = []
    
    def add_employee(self, employee):
        self.employees.append(employee)
    
    def get_details(self):
        base = super().get_details()
        return f"{base}, Department: {self.department}, Manages: {len(self.employees)}"

manager = Manager("Alice", 80000, "IT")
emp1 = Employee("Bob", 50000)
emp2 = Employee("Charlie", 55000)

manager.add_employee(emp1)
manager.add_employee(emp2)

print(manager.get_details())

# Practice Exercise:
# Create Shape parent class and Circle, Rectangle child classes with area methods

# ============================================
# 4.8: DECORATORS - BASICS (Grade 11-12)
# ============================================
"""
What are Decorators?
--------------------
Functions that modify the behavior of other functions.

Think of decorators like gift wrapping:
- Original function = gift
- Decorator = wrapping paper
- Wrapped function = decorated gift

Syntax: @decorator_name above function definition
"""

# Example 1: Simple decorator
def uppercase_decorator(func):
    def wrapper():
        result = func()
        return result.upper()
    return wrapper

@uppercase_decorator
def greet():
    return "hello, world"

print(greet())  # HELLO, WORLD

# Example 2: Decorator with arguments
def repeat_decorator(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(result)
        print(result)  # Repeat
        return result
    return wrapper

@repeat_decorator
def say_hello(name):
    return f"Hello, {name}!"

say_hello("Alice")

# Example 3: Timer decorator
import time

def timer_decorator(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end-start:.4f} seconds")
        return result
    return wrapper

@timer_decorator
def slow_function():
    time.sleep(1)
    return "Done"

slow_function()

# Example 4: Debug decorator
def debug_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper

@debug_decorator
def add(a, b):
    return a + b

add(3, 5)

# Example 5: Multiple decorators
def bold(func):
    def wrapper():
        return "<b>" + func() + "</b>"
    return wrapper

def italic(func):
    def wrapper():
        return "<i>" + func() + "</i>"
    return wrapper

@bold
@italic
def text():
    return "Hello"

print(text())  # <b><i>Hello</i></b>

# Practice Exercise:
# Create a decorator that logs function calls to a file

# ============================================
# 4.9: GENERATORS (Grade 12)
# ============================================
"""
What are Generators?
--------------------
Functions that return an iterator using 'yield' instead of 'return'.

Benefits:
- Memory efficient (generates values on-the-fly)
- Can represent infinite sequences
- Lazy evaluation (compute only when needed)

Regular function: Returns all values at once
Generator: Returns one value at a time when asked
"""

# Example 1: Simple generator
def count_up_to(n):
    count = 1
    while count <= n:
        yield count  # Pause and return value
        count += 1

# Using the generator
counter = count_up_to(5)
print("Generator:", counter)

for num in counter:
    print(num)

# Example 2: Generator vs regular function
# Regular function - uses more memory
def squares_list(n):
    result = []
    for i in range(1, n+1):
        result.append(i ** 2)
    return result

# Generator - memory efficient
def squares_generator(n):
    for i in range(1, n+1):
        yield i ** 2

# Using them
squares_l = squares_list(5)
squares_g = squares_generator(5)

print("List:", squares_l)
print("Generator:", list(squares_g))

# Example 3: Infinite generator
def infinite_sequence():
    num = 0
    while True:
        yield num
        num += 1

# Use with caution!
gen = infinite_sequence()
print("First 10 numbers:")
for _ in range(10):
    print(next(gen), end=" ")
print()

# Example 4: Fibonacci generator
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

fib = fibonacci()
print("First 10 Fibonacci numbers:")
for _ in range(10):
    print(next(fib), end=" ")
print()

# Example 5: Generator expression (like list comprehension)
# List comprehension
squares_list = [x**2 for x in range(10)]

# Generator expression
squares_gen = (x**2 for x in range(10))

print("\nList:", squares_list)
print("Generator:", squares_gen)
print("List from generator:", list(squares_gen))

# Example 6: Real-world - Reading large file
def read_large_file(filename):
    """Generator to read file line by line"""
    try:
        with open(filename, 'r') as file:
            for line in file:
                yield line.strip()
    except FileNotFoundError:
        return

# Usage
for line in read_large_file("example.txt"):
    print(line)

# Practice Exercise:
# Create a generator for prime numbers

# ============================================
# 4.10: ADVANCED TOPICS OVERVIEW (Grade 12)
# ============================================
"""
Other Advanced Topics to Explore:
----------------------------------
You've learned a lot! Here are more topics to explore on your own:

1. List/Dict/Set Advanced Operations
   - zip(), enumerate(), sorted() with key
   - Dictionary merging, nested structures
   
2. String Advanced Methods
   - Regular expressions (re module)
   - String formatting (format spec)
   
3. Functional Programming
   - Pure functions, immutability
   - Higher-order functions
   
4. Context Managers
   - The 'with' statement
   - Creating custom context managers
   
5. Itertools Module
   - permutations, combinations
   - product, cycle, repeat
   
6. Data Classes (Python 3.7+)
   - @dataclass decorator
   - Simplified class creation
   
7. Type Hints
   - Adding type annotations
   - Using mypy for type checking
   
8. Async Programming
   - async/await
   - Asyncio library
   
9. Testing
   - unittest, pytest
   - Test-driven development
   
10. Popular Libraries
    - NumPy (numerical computing)
    - Pandas (data analysis)
    - Matplotlib (plotting)
    - Requests (HTTP)
    - Flask/Django (web frameworks)
"""

# Example: Quick demos of some advanced features

# zip() - combine multiple iterables
names = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78]
for name, score in zip(names, scores):
    print(f"{name}: {score}")

# enumerate() - get index and item
fruits = ["apple", "banana", "orange"]
for index, fruit in enumerate(fruits, 1):  # Start from 1
    print(f"{index}. {fruit}")

# sorted() with key
students = [
    {"name": "Alice", "grade": 85},
    {"name": "Bob", "grade": 92},
    {"name": "Charlie", "grade": 78}
]
sorted_students = sorted(students, key=lambda s: s["grade"], reverse=True)
for s in sorted_students:
    print(f"{s['name']}: {s['grade']}")

# any() and all()
numbers = [2, 4, 6, 8, 10]
print("All even?", all(n % 2 == 0 for n in numbers))
print("Any > 5?", any(n > 5 for n in numbers))

# ============================================
# LEVEL 4 COMPLETE & FINAL SUMMARY
# ============================================
"""
🎉🎉🎉 CONGRATULATIONS! YOU'VE COMPLETED ALL 4 LEVELS! 🎉🎉🎉

Your Python Journey - What You've Mastered:
============================================

LEVEL 1 - Fundamentals:
✓ Comments, Print, Variables
✓ Data Types (int, float, str, bool)
✓ Arithmetic Operations
✓ User Input, Type Conversion

LEVEL 2 - Building Blocks:
✓ Strings (indexing, slicing, methods)
✓ Lists & Tuples
✓ Conditionals (if/elif/else)
✓ Loops (while, for)
✓ Loop control (break, continue)

LEVEL 3 - Intermediate:
✓ Dictionaries & Sets
✓ Functions (parameters, return, scope)
✓ List/Dict/Set Comprehensions
✓ Advanced function concepts (*args, **kwargs, recursion)

LEVEL 4 - Advanced:
✓ Lambda functions
✓ Map, Filter, Reduce
✓ Exception Handling
✓ File I/O
✓ Modules & Imports
✓ Object-Oriented Programming
✓ Inheritance
✓ Decorators & Generators

You are now a proficient Python programmer! 🐍💪
"""

# ============================================
# FINAL PROJECT IDEAS
# ============================================
"""
CAPSTONE PROJECT IDEAS:
=======================

1. Student Management System
   - OOP with Student, Teacher, Course classes
   - File storage (JSON/CSV)
   - Search, filter, reporting
   - Grade calculations

2. Personal Finance Tracker
   - Track income and expenses
   - Categories and budgets
   - Data visualization
   - Export reports

3. To-Do List Application
   - Add, edit, delete tasks
   - Priority levels, due dates
   - File persistence
   - Filter and search

4. Text-Based RPG Game
   - Character classes (OOP)
   - Inventory system
   - Combat mechanics
   - Save/load game state

5. Data Analysis Tool
   - Read CSV files
   - Statistical calculations
   - Data filtering and transformation
   - Generate reports

6. Web Scraper
   - Extract data from websites
   - Parse HTML
   - Store results in files
   - Handle exceptions

7. Simple Chat Application
   - Client-server architecture
   - Socket programming
   - Multiple users
   - Message history

8. File Organizer
   - Sort files by type/date
   - Rename in bulk
   - Duplicate finder
   - Automated organization

NEXT STEPS:
===========
1. Build projects to practice what you've learned
2. Contribute to open-source projects
3. Learn popular libraries (NumPy, Pandas, etc.)
4. Explore web development (Flask, Django)
5. Study data science and machine learning
6. Learn algorithms and data structures
7. Practice on coding challenge websites

RECOMMENDED RESOURCES:
======================
📚 Books:
- "Automate the Boring Stuff with Python"
- "Python Crash Course"
- "Fluent Python"

🌐 Websites:
- python.org (official documentation)
- realpython.com (tutorials)
- leetcode.com (practice problems)
- github.com (explore projects)

💡 Keep Learning:
- Follow Python blogs and podcasts
- Join Python communities
- Attend meetups and conferences
- Never stop building and experimenting!

=====================================================
🎓 YOU DID IT! YOU'RE NOW A PYTHON PROGRAMMER! 🎓
=====================================================

Remember: The best way to get better is to keep coding every day!

Happy coding, and may your bugs be few! 🐛🔨
"""

print("\n" + "="*70)
print(" " * 15 + "🎉 CONGRATULATIONS! 🎉")
print("="*70)
print(" " * 10 + "You've completed the Python Learning Journey!")
print(" " * 12 + "From beginner to advanced in 4 levels")
print("="*70)
print("\n🌟 You are now ready to build amazing projects with Python! 🌟")
print("\nKeep practicing, keep building, keep learning!")
print("The journey doesn't end here - it's just the beginning! 🚀")
print("="*70)
