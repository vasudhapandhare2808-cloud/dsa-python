"""
Topic: Lists in Python
Author: Vasudha Pandhare
Description:
This program demonstrates how to create and access lists.
"""

# ==========================
# List Creation
# ==========================

fruits = ["Apple", "Banana", "Orange", "Mango"]

# ==========================
# Display List
# ==========================

print("Complete List:")
print(fruits)

print("\nFirst Fruit:", fruits[0])
print("Last Fruit:", fruits[-1])

print("\nAll Fruits:")

for fruit in fruits:
    print(fruit)