# 1. What is sorted()?
#
# sorted() is a built-in Python function that returns a new sorted list from any iterable.
#
# It does not modify the original iterable.
#
# Syntax:
#
# sorted(iterable, key=None, reverse=False)
#
# Parameter	Description
# iterable	Any iterable object (list, tuple, string, dict keys, etc.)
# key	Function that serves as a key for sorting
# reverse	If True, sorts in descending order
# 🔹 2. Basic Usage
# nums = [5, 2, 9, 1, 7]
# sorted_nums = sorted(nums)
# print(sorted_nums)  # [1, 2, 5, 7, 9]
# print(nums)         # [5, 2, 9, 1, 7]  (original not changed)
#
# 🔹 3. Reverse Sorting
# nums = [5, 2, 9, 1, 7]
# print(sorted(nums, reverse=True))  # [9, 7, 5, 2, 1]
#
# 🔹 4. Sorting Strings
# words = ["apple", "banana", "cherry"]
# print(sorted(words))  # ['apple', 'banana', 'cherry']
# print(sorted(words, reverse=True))  # ['cherry', 'banana', 'apple']
#
#
# Strings are sorted lexicographically (alphabetically).
#
# 🔹 5. Using key Parameter
# ✅ 5.1 Sort by Length of Strings
# words = ["apple", "bat", "elephant", "cat"]
# sorted_by_len = sorted(words, key=len)
# print(sorted_by_len)  # ['bat', 'cat', 'apple', 'elephant']
#
# ✅ 5.2 Sort by Custom Function
# nums = [5, 2, 9, 1, 7]
# sorted_by_mod3 = sorted(nums, key=lambda x: x % 3)
# print(sorted_by_mod3)  # [9, 3, 6, 2, 5]  (example)
#
# 🔹 6. Sorting Tuples
# data = [(1, 'apple'), (3, 'banana'), (2, 'cherry')]
#
# # Sort by first element (default)
# print(sorted(data))
# # [(1, 'apple'), (2, 'cherry'), (3, 'banana')]
#
# # Sort by second element
# print(sorted(data, key=lambda x: x[1]))
# # [(1, 'apple'), (3, 'banana'), (2, 'cherry')]
#
# 🔹 7. Sorting Dictionary
#
# Important: sorted() only sorts keys or items, not the dictionary itself.
#
# d = {"apple": 3, "banana": 1, "cherry": 2}
#
# # Sort keys
# print(sorted(d))  # ['apple', 'banana', 'cherry']
#
# # Sort by values
# print(sorted(d.items(), key=lambda x: x[1]))
# # [('banana', 1), ('cherry', 2), ('apple', 3)]
#
# 🔹 8. Stability of sorted()
#
# Python’s sorted() is stable, meaning if two elements are equal, their original order is preserved.
#
# data = [("a", 2), ("b", 1), ("c", 2)]
# print(sorted(data, key=lambda x: x[1]))
# # [('b', 1), ('a', 2), ('c', 2)]  -> 'a' comes before 'c'
#
# 🔹 9. Sorting Strings by Case-Insensitive
# words = ["apple", "Banana", "cherry", "Apricot"]
# sorted_words = sorted(words, key=str.lower)
# print(sorted_words)  # ['apple', 'Apricot', 'Banana', 'cherry']
#
# 🔹 10. Comparison with list.sort()
# Feature	sorted()	list.sort()
# Returns	New list	None (in-place)
# Works on	Any iterable	List only
# Original	Not changed	Modified
# Can use key/reverse	Yes	Yes
# nums = [5, 2, 9]
# nums.sort()
# print(nums)  # [2, 5, 9]  (in-place)
#
# 🔹 11. Real-World Examples
#
# Sort students by score
#
# students = [{"name":"Alex","score":85},{"name":"Bob","score":92}]
# sorted_students = sorted(students, key=lambda x: x['score'], reverse=True)
# print(sorted_students)
#
#
# Sort words by last letter
#
# words = ["apple", "banana", "cherry"]
# print(sorted(words, key=lambda x: x[-1]))  # ['banana', 'apple', 'cherry']
#
#
# ✅ Key Takeaways
#
# sorted() → returns new sorted list, stable sort.
#
# Works with lists, tuples, strings, dictionaries, custom objects.
#
# key → define custom sort logic.
#
# reverse=True → descending order.
#
# 1. Sort a List of Numbers
# nums = [5, 2, 9, 1, 7]
# sorted_nums = sorted(nums)
# print(sorted_nums)  # [1, 2, 5, 7, 9]
#
#
# 🔑 Concept: Basic ascending sort.
# ⏱ Complexity: O(n log n)
#
# ✅ 2. Sort a List in Descending Order
# nums = [5, 2, 9, 1, 7]
# sorted_nums = sorted(nums, reverse=True)
# print(sorted_nums)  # [9, 7, 5, 2, 1]
#
#
# 🔑 Concept: reverse=True
#
# ✅ 3. Sort Strings Alphabetically
# words = ["banana", "apple", "cherry"]
# print(sorted(words))  # ['apple', 'banana', 'cherry']
#
#
# 🔑 Concept: Lexicographical sort
#
# ✅ 4. Sort Strings by Length
# words = ["apple", "bat", "elephant", "cat"]
# sorted_words = sorted(words, key=len)
# print(sorted_words)  # ['bat', 'cat', 'apple', 'elephant']
#
#
# 🔑 Concept: key parameter
#
# ✅ 5. Sort Tuples by Second Element
# data = [(1, 'apple'), (3, 'banana'), (2, 'cherry')]
# sorted_data = sorted(data, key=lambda x: x[1])
# print(sorted_data)
# # [(1, 'apple'), (3, 'banana'), (2, 'cherry')]
#
#
# 🔑 Concept: Custom sorting with lambda
#
# ✅ 6. Sort Dictionary by Values
# d = {"apple": 3, "banana": 1, "cherry": 2}
# sorted_d = dict(sorted(d.items(), key=lambda x: x[1]))
# print(sorted_d)
# # {'banana': 1, 'cherry': 2, 'apple': 3}
#
#
# 🔑 Concept: Sorting dictionary items
#
# ✅ 7. Sort Words by Last Letter
# words = ["apple", "banana", "cherry"]
# sorted_words = sorted(words, key=lambda x: x[-1])
# print(sorted_words)  # ['banana', 'apple', 'cherry']
#
#
# 🔑 Concept: Sorting with custom logic
#
# ✅ 8. Sort List of Dictionaries by Key
# students = [{"name":"Alex","score":85},{"name":"Bob","score":92}]
# sorted_students = sorted(students, key=lambda x: x['score'], reverse=True)
# print(sorted_students)
# # [{'name': 'Bob', 'score': 92}, {'name': 'Alex', 'score': 85}]
#
#
# 🔑 Concept: Sorting objects/dictionaries
#
# ✅ 9. Case-Insensitive Sorting
# words = ["apple", "Banana", "cherry", "Apricot"]
# sorted_words = sorted(words, key=str.lower)
# print(sorted_words)  # ['apple', 'Apricot', 'Banana', 'cherry']
#
#
# 🔑 Concept: Using string methods with key
#
# ✅ 10. Sort List by Number of Vowels in Each Word
# def count_vowels(word):
#     return sum(1 for ch in word.lower() if ch in "aeiou")
#
# words = ["apple", "bat", "elephant", "cat"]
# sorted_words = sorted(words, key=count_vowels, reverse=True)
# print(sorted_words)
# # ['elephant', 'apple', 'bat', 'cat']
#
#
# 🔑 Concept: Complex custom sort using key function
#
# 🚀 Summary
#
# sorted() → returns new sorted list (original remains unchanged).
#
# key → custom sorting logic.
#
# reverse=True → descending sort.
#
# Works on lists, tuples, strings, dictionaries, objects.