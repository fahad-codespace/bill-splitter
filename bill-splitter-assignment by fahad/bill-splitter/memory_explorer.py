"""
Memory Explorer
Run: python memory_explorer.py

Predictions are written beside the print statements. Exact reference counts can
vary because Python may create temporary references while evaluating a call.
"""

import gc
import sys

print("1. Names point to objects")
a = [1, 2, 3]
b = a
print(a)          # Prediction: [1, 2, 3]
print(a is b)     # Prediction: True (both names refer to the same list)

print("\n2. Changing a shared mutable object")
b.append(4)
print(a)          # Prediction: [1, 2, 3, 4] (the same list was changed)
print(b)          # Prediction: [1, 2, 3, 4]

print("\n3. Equal values do not always mean same object")
c = [1, 2, 3, 4]
print(a == c)     # Prediction: True (their contents are equal)
print(a is c)     # Prediction: False (they are separate list objects)

print("\n4. Immutable integers")
number = 10
old_id = id(number)
number += 1
print(number)     # Prediction: 11
print(id(number) == old_id)  # Prediction: False (a new integer object is assigned)

print("\n5. None comparison")
value = None
print(value is None)  # Prediction: True

print("\n6. Reference count")
item = []
alias = item
print(sys.getrefcount(item) >= 2)  # Prediction: True; exact count may vary
del alias
print("The alias was deleted.")    # Prediction: this message is printed

print("\n7. Garbage collection of a cycle")
first = []
second = []
first.append(second)
second.append(first)
del first
del second
collected = gc.collect()
print(collected >= 0)  # Prediction: True; the exact collected count may vary
print("Memory exploration complete.")
# This file demonstrates Python memory management and object identity.
