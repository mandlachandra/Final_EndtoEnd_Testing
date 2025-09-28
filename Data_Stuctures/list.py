# # 1. What is a List?
# #
# # A list is a dynamic array in Python.
# #
# # Stores multiple items in a single variable.
# #
# # Example:
# #
# # nums = [1, 2, 3, 4, 5]
# # fruits = ["apple", "banana", "cherry"]
# # mixed = [10, "hello", 3.5, True]
# #
# #
# # ✔ Ordered (index-based)
# # ✔ Mutable (can change values)
# # ✔ Heterogeneous (can store different data types)
# #
# # 🔹 2. Basic Operations
# # nums = [10, 20, 30, 40]
# #
# # print(nums[0])     # 10  (indexing)
# # print(nums[-1])    # 40  (negative index)
# # print(nums[1:3])   # [20, 30] (slicing)
# #
# #
# # ✅ Update
# #
# # nums[1] = 25   # [10, 25, 30, 40]
# #
# #
# # ✅ Add elements
# #
# # nums.append(50)       # add at end
# # nums.insert(1, 15)    # insert at index
# #
# #
# # ✅ Remove elements
# #
# # nums.remove(25)       # remove by value
# # nums.pop()            # remove last
# # nums.pop(0)           # remove index
# # del nums[1]           # delete element
# #
# #
# # ✅ Length & Membership
# #
# # print(len(nums))   # 4
# # print(30 in nums)  # True
# #
# # 🔹 3. Common List Methods
# # nums = [5, 1, 4, 2, 3]
# #
# # nums.sort()       # [1, 2, 3, 4, 5]
# # nums.reverse()    # [5, 4, 3, 2, 1]
# # print(max(nums))  # 5
# # print(min(nums))  # 1
# # print(sum(nums))  # 15
# #
# # 🔹 4. Traversing a List
# # nums = [10, 20, 30]
# #
# # for n in nums:
# #     print(n)
# #
# # # With index
# # for i, n in enumerate(nums):
# #     print(i, n)
# #
# # 🔹 5. List Comprehension (Very Popular in Interviews)
# # nums = [1, 2, 3, 4, 5]
# #
# # squares = [x**2 for x in nums]
# # print(squares)   # [1, 4, 9, 16, 25]
# #
# # evens = [x for x in nums if x % 2 == 0]
# # print(evens)     # [2, 4]
# #
# # 🔹 6. Algorithms with Lists
# # ✅ 1. Reverse a List
# # nums = [1, 2, 3, 4]
# # print(nums[::-1])   # [4, 3, 2, 1]
# #
# # ✅ 2. Find Maximum & Minimum
# # nums = [10, 50, 20, 5]
# # print(max(nums))   # 50
# # print(min(nums))   # 5
# #
# # ✅ 3. Remove Duplicates
# # nums = [1, 2, 2, 3, 4, 4, 5]
# # unique = list(set(nums))
# # print(unique)      # [1, 2, 3, 4, 5]
# #
# # ✅ 4. Merge Two Lists
# # a = [1, 2, 3]
# # b = [4, 5, 6]
# # merged = a + b
# # print(merged)      # [1, 2, 3, 4, 5, 6]
# #
# # ✅ 5. Find Second Largest
# # nums = [10, 20, 4, 45, 99]
# # nums.sort()
# # print(nums[-2])    # 45
# #
# # 🔹 7. Advanced Concepts
# #
# # Nested Lists (2D arrays)
# #
# # matrix = [[1,2,3],[4,5,6],[7,8,9]]
# # print(matrix[1][2])   # 6
# #
# #
# # List vs Array
# #
# # List → dynamic, can hold multiple types.
# #
# # Array (from array module) → fixed type, more memory-efficient.
# #
# # Useful Modules
# #
# # itertools → combinations, permutations
# #
# # collections → Counter, deque
# #
# # 🔹 8. Common Interview Questions on Lists
# #
# # Reverse a list without using reverse()
# #
# # Find the largest & second largest element
# #
# # Remove duplicates while preserving order
# #
# # Rotate a list (cyclic rotation)
# #
# # Flatten a nested list
# #
# # Find pairs with a given sum
# #
# # Check if two lists are equal
# #
# # Sort list of strings by length
# #
# # Intersection of two lists
# #
# # Implement a stack/queue using lists
# #
# # ✅ Key Idea: Treat lists as dynamic arrays.
# # For interview problems:
# #
# # Think about iteration (for loops).
# #
# # Use set() for uniqueness.
# #
# # Use slicing & comprehension for concise solutions.
#
# 1. Reverse a List
# def reverse_list(lst):
#     return lst[::-1]
#
# print(reverse_list([1, 2, 3, 4]))
# # Output: [4, 3, 2, 1]
#
#
# 🔑 Concept → Slicing.
# ⏱ Complexity: O(n).
#
# ✅ 2. Find Maximum and Minimum in a List
# def find_min_max(lst):
#     return min(lst), max(lst)
#
# print(find_min_max([10, 25, 3, 99, 45]))
# # Output: (3, 99)
#
#
# 🔑 Concept → Built-in functions.
# ⏱ Complexity: O(n).
#
# ✅ 3. Find Second Largest Element
# def second_largest(lst):
#     unique = list(set(lst))
#     unique.sort()
#     return unique[-2]
#
# print(second_largest([10, 20, 4, 45, 99]))
# # Output: 45
#
#
# 🔑 Concept → Remove duplicates + sorting.
# ⏱ Complexity: O(n log n).
#
# ✅ 4. Remove Duplicates
# def remove_duplicates(lst):
#     return list(dict.fromkeys(lst))
#
# print(remove_duplicates([1, 2, 2, 3, 4, 4, 5]))
# # Output: [1, 2, 3, 4, 5]
#
#
# 🔑 Concept → dict.fromkeys() preserves order.
# ⏱ Complexity: O(n).
#
# ✅ 5. Rotate List (Cyclic Rotation)
# def rotate_list(lst, k):
#     k = k % len(lst)
#     return lst[-k:] + lst[:-k]
#
# print(rotate_list([1, 2, 3, 4, 5], 2))
# # Output: [4, 5, 1, 2, 3]
#
#
# 🔑 Concept → Slicing + modulo.
# ⏱ Complexity: O(n).
#
# ✅ 6. Merge Two Sorted Lists
# def merge_sorted(a, b):
#     return sorted(a + b)
#
# print(merge_sorted([1, 3, 5], [2, 4, 6]))
# # Output: [1, 2, 3, 4, 5, 6]
#
#
# 🔑 Concept → Sorting after merge.
# ⏱ Complexity: O((m+n) log(m+n)).
#
# ✅ 7. Find Pairs with a Given Sum
# def pairs_with_sum(lst, target):
#     seen = set()
#     pairs = []
#     for num in lst:
#         if target - num in seen:
#             pairs.append((num, target-num))
#         seen.add(num)
#     return pairs
#
# print(pairs_with_sum([1, 2, 3, 4, 5], 6))
# # Output: [(4, 2), (5, 1)]
#
#
# 🔑 Concept → Hashing.
# ⏱ Complexity: O(n).
#
# ✅ 8. Flatten a Nested List
# def flatten_list(nested):
#     result = []
#     for i in nested:
#         if isinstance(i, list):
#             result.extend(flatten_list(i))
#         else:
#             result.append(i)
#     return result
#
# print(flatten_list([[1, 2], [3, [4, 5]], 6]))
# # Output: [1, 2, 3, 4, 5, 6]
#
#
# 🔑 Concept → Recursion.
# ⏱ Complexity: O(n).
#
# ✅ 9. Intersection of Two Lists
# def intersection(a, b):
#     return list(set(a) & set(b))
#
# print(intersection([1, 2, 3, 4], [3, 4, 5, 6]))
# # Output: [3, 4]
#
#
# 🔑 Concept → Set operations.
# ⏱ Complexity: O(min(n, m)).
#
# ✅ 10. Implement Stack Using List
# class Stack:
#     def __init__(self):
#         self.stack = []
#
#     def push(self, item):
#         self.stack.append(item)
#
#     def pop(self):
#         return self.stack.pop() if self.stack else None
#
#     def peek(self):
#         return self.stack[-1] if self.stack else None
#
#     def is_empty(self):
#         return len(self.stack) == 0
#
# s = Stack()
# s.push(10); s.push(20); s.push(30)
# print(s.pop())    # 30
# print(s.peek())   # 20
#
#
# 🔑 Concept → Stack implementation using list.
# ⏱ Complexity: Push & Pop → O(1).
#
# 🚀 Summary (List Interview Programs)
#
# Reverse a list
#
# Find min/max
#
# Find second largest
#
# Remove duplicates
#
# Rotate list
#
# Merge sorted lists
#
# Pairs with sum
#
# Flatten nested list
#
# Intersection of lists
#
# Stack implementation