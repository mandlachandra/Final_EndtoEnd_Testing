# # 1. What is a Dictionary?
# #
# # A dictionary is a collection of key-value pairs.
# #
# # Keys must be unique & immutable (string, number, tuple).
# #
# # Values can be of any type (int, list, dict, etc.).
# #
# # student = {
# #     "name": "Alex",
# #     "age": 25,
# #     "course": "Python"
# # }
# #
# #
# # ✔ Unordered (Python < 3.7) but insertion ordered (Python ≥ 3.7)
# # ✔ Mutable
# # ✔ Dynamic
# #
# # 🔹 2. Basic Operations
# # # Access values
# # print(student["name"])     # Alex
# # print(student.get("age"))  # 25
# #
# # # Add new key-value
# # student["grade"] = "A"
# #
# # # Update value
# # student["age"] = 26
# #
# # # Delete
# # del student["course"]
# # print(student)
# #
# # 🔹 3. Dictionary Methods
# # d = {"a": 1, "b": 2, "c": 3}
# #
# # print(d.keys())      # dict_keys(['a','b','c'])
# # print(d.values())    # dict_values([1,2,3])
# # print(d.items())     # dict_items([('a',1),('b',2),('c',3)])
# #
# # # pop
# # d.pop("b")          # removes key b
# # print(d)            # {'a':1, 'c':3}
# #
# # # clear
# # d.clear()           # {}
# #
# # 🔹 4. Traversing a Dictionary
# # user = {"name": "Sam", "age": 30, "city": "NY"}
# #
# # for key in user:
# #     print(key, ":", user[key])
# #
# # # OR
# # for k, v in user.items():
# #     print(k, "->", v)
# #
# # 🔹 5. Dictionary Comprehension
# # # Square of numbers
# # squares = {x: x**2 for x in range(5)}
# # print(squares)   # {0:0, 1:1, 2:4, 3:9, 4:16}
# #
# # # Filtering
# # even_squares = {x: x**2 for x in range(10) if x % 2 == 0}
# # print(even_squares)   # {0:0, 2:4, 4:16, 6:36, 8:64}
# #
# # 🔹 6. Algorithms & Common Problems
# # ✅ 1. Count Frequency of Elements
# # def char_frequency(s):
# #     freq = {}
# #     for ch in s:
# #         freq[ch] = freq.get(ch, 0) + 1
# #     return freq
# #
# # print(char_frequency("hello"))
# # # {'h':1, 'e':1, 'l':2, 'o':1}
# #
# # ✅ 2. Merge Two Dictionaries
# # d1 = {"a": 1, "b": 2}
# # d2 = {"b": 3, "c": 4}
# #
# # merged = {**d1, **d2}
# # print(merged)   # {'a':1, 'b':3, 'c':4}
# #
# # ✅ 3. Find Key with Maximum Value
# # scores = {"Alex": 85, "Bob": 92, "Chris": 78}
# # topper = max(scores, key=scores.get)
# # print(topper)   # Bob
# #
# # ✅ 4. Group Words by Length
# # words = ["apple", "bat", "car", "elephant"]
# # grouped = {}
# #
# # for word in words:
# #     length = len(word)
# #     grouped.setdefault(length, []).append(word)
# #
# # print(grouped)
# # # {5: ['apple'], 3: ['bat','car'], 8: ['elephant']}
# #
# # ✅ 5. Invert a Dictionary (swap keys & values)
# # d = {"a": 1, "b": 2, "c": 3}
# # inv = {v: k for k, v in d.items()}
# # print(inv)   # {1:'a', 2:'b', 3:'c'}
# #
# # 🔹 7. Real-World Applications
# #
# # Word frequency counter (NLP, text analytics).
# #
# # Caching / lookup tables.
# #
# # JSON parsing (APIs return JSON which is a dictionary).
# #
# # Graph representation (Adjacency list).
# #
# # Configuration mapping (settings, environment variables).
# #
# # 🔹 8. Interview Questions on Dictionaries
# #
# # Count frequency of characters/words.
# #
# # Merge two dictionaries.
# #
# # Find top N keys with highest values.
# #
# # Remove duplicates from list using dictionary.
# #
# # Convert 2 lists into a dictionary.
# #
# # Check if two dictionaries are equal.
# #
# # Implement LRU cache using dictionary.
# #
# # Group words by first letter.
# #
# # Sort dictionary by values.
# #
# # Nested dictionary flattening.
#
# 1. Count Frequency of Characters in a String
# def char_frequency(s):
#     freq = {}
#     for ch in s:
#         freq[ch] = freq.get(ch, 0) + 1
#     return freq
#
# print(char_frequency("hello"))
# # Output: {'h': 1, 'e': 1, 'l': 2, 'o': 1}
#
#
# 🔑 Concept → Counting with dictionary.
# ⏱ Complexity: O(n).
#
# ✅ 2. Merge Two Dictionaries
# d1 = {"a": 1, "b": 2}
# d2 = {"b": 3, "c": 4}
#
# merged = {**d1, **d2}
# print(merged)
# # Output: {'a': 1, 'b': 3, 'c': 4}
#
#
# 🔑 Concept → Dictionary unpacking.
# ⏱ Complexity: O(n+m).
#
# ✅ 3. Find Key with Maximum Value
# scores = {"Alex": 85, "Bob": 92, "Chris": 78}
# topper = max(scores, key=scores.get)
# print(topper)
# # Output: Bob
#
#
# 🔑 Concept → max() with custom key.
# ⏱ Complexity: O(n).
#
# ✅ 4. Convert Two Lists into a Dictionary
# keys = ["name", "age", "city"]
# values = ["Alice", 25, "New York"]
#
# d = dict(zip(keys, values))
# print(d)
# # Output: {'name': 'Alice', 'age': 25, 'city': 'New York'}
#
#
# 🔑 Concept → zip().
# ⏱ Complexity: O(n).
#
# ✅ 5. Remove Duplicate Values
# d = {"a": 1, "b": 2, "c": 1, "d": 3}
# unique = {}
# for k, v in d.items():
#     if v not in unique.values():
#         unique[k] = v
# print(unique)
# # Output: {'a': 1, 'b': 2, 'd': 3}
#
#
# 🔑 Concept → Filtering with dictionary.
# ⏱ Complexity: O(n²) naive (can optimize with set).
#
# ✅ 6. Sort Dictionary by Values
# d = {"apple": 3, "banana": 1, "cherry": 2}
# sorted_d = dict(sorted(d.items(), key=lambda x: x[1]))
# print(sorted_d)
# # Output: {'banana': 1, 'cherry': 2, 'apple': 3}
#
#
# 🔑 Concept → Sorting with sorted().
# ⏱ Complexity: O(n log n).
#
# ✅ 7. Invert a Dictionary (Swap Keys & Values)
# d = {"a": 1, "b": 2, "c": 3}
# inverted = {v: k for k, v in d.items()}
# print(inverted)
# # Output: {1: 'a', 2: 'b', 3: 'c'}
#
#
# 🔑 Concept → Dictionary comprehension.
# ⏱ Complexity: O(n).
#
# ✅ 8. Group Words by Length
# words = ["apple", "bat", "car", "elephant"]
# grouped = {}
# for word in words:
#     grouped.setdefault(len(word), []).append(word)
#
# print(grouped)
# # Output: {5: ['apple'], 3: ['bat', 'car'], 8: ['elephant']}
#
#
# 🔑 Concept → setdefault() for grouping.
# ⏱ Complexity: O(n).
#
# ✅ 9. Find Common Keys in Two Dictionaries
# d1 = {"a": 1, "b": 2, "c": 3}
# d2 = {"b": 20, "c": 30, "d": 40}
#
# common = d1.keys() & d2.keys()
# print(common)
# # Output: {'b', 'c'}
#
#
# 🔑 Concept → Set operations on dictionary keys.
# ⏱ Complexity: O(min(n,m)).
#
# ✅ 10. Nested Dictionary Flattening
# def flatten_dict(d, parent_key="", sep="."):
#     items = {}
#     for k, v in d.items():
#         new_key = parent_key + sep + k if parent_key else k
#         if isinstance(v, dict):
#             items.update(flatten_dict(v, new_key, sep=sep))
#         else:
#             items[new_key] = v
#     return items
#
# nested = {"a": {"b": {"c": 1}}, "d": 2}
# print(flatten_dict(nested))
# # Output: {'a.b.c': 1, 'd': 2}
#
#
# 🔑 Concept → Recursion.
# ⏱ Complexity: O(n).
#
# 🚀 Summary (Dictionary Interview Programs)
#
# Count frequency of characters
#
# Merge two dictionaries
#
# Find key with max value
#
# Convert lists → dictionary
#
# Remove duplicate values
#
# Sort dictionary by values
#
# Invert dictionary (swap keys/values)
#
# Group words by length