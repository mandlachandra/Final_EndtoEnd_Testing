# # #Reverse words in a string
# # s1 = "Python interview questions"
# # print(' '.join(s1.split()[::-1]))
# #
# # #find second largest number
# # num = [10, 20, 4, 45, 99]
# # print(sorted(set(num))[-2])
# #
# # #rotate a list
# # nums = [1, 2, 3, 4, 5]
# # k = 4
# # print(nums[-k:] + nums[:-k])
#
# # #Count frequency of words in a sentence
# # from collections import Counter
# # s = "python python code test code"
# # print(Counter(s.split()))
#
# #merge 2 dictionaries
# d1 = {'a':10,'b':20}
# d2 = {'c':30,'d':40}
# merged = (d1,d2)
# print(merged)
#
# 1. FizzBuzz
# for i in range(1, 21):
#     if i % 3 == 0 and i % 5 == 0:
#         print("FizzBuzz")
#     elif i % 3 == 0:
#         print("Fizz")
#     elif i % 5 == 0:
#         print("Buzz")
#     else:
#         print(i)
#
# 2. Even or Odd
# for i in range(1, 11):
#     print(f"{i} is Even" if i % 2 == 0 else f"{i} is Odd")
#
# 3. Factorial of a Number
# num = 5
# fact = 1
# for i in range(1, num + 1):
#     fact *= i
# print(f"Factorial of {num} is {fact}")
#
# 4. Prime Number Check
# num = 17
# is_prime = all(num % i != 0 for i in range(2, int(num**0.5) + 1))
# print(f"{num} is Prime") if is_prime else print(f"{num} is Not Prime")
#
# 5. Sum of Digits
# num = 12345
# print(sum(int(d) for d in str(num)))  # 15
#
# 6. Armstrong Number
# num = 153
# order = len(str(num))
# total = sum(int(d)**order for d in str(num))
# print(f"{num} is Armstrong") if total == num else print(f"{num} is Not Armstrong")
#
# 7. Palindrome String
# s = "madam"
# print(f"{s} is Palindrome") if s == s[::-1] else print(f"{s} is Not Palindrome")
#
# 8. Maximum in a List
# nums = [10, 25, 3, 99, 47]
# print(f"Max value: {max(nums)}")
#
# 9. Remove Duplicates from List
# nums = [1, 2, 2, 3, 4, 4, 5]
# print(list(set(nums)))  # [1, 2, 3, 4, 5]
#
# 10. Reverse a Number
# num = 1234
# rev = int(str(num)[::-1])
# print(f"Reversed Number: {rev}")  # 4321
#
# 11. Count Vowels in a String
# s = "automation testing"
# vowels = "aeiou"
# count = sum(1 for ch in s if ch.lower() in vowels)
# print(f"Vowel Count: {count}")
#
# 12. Word Frequency (Using Counter)
# from collections import Counter
# s = "python python code test code"
# print(Counter(s.split()))
# # Counter({'python': 2, 'code': 2, 'test': 1})
#
# 13. Second Largest Number
# nums = [10, 20, 4, 45, 99]
# unique_nums = sorted(set(nums))
# print(unique_nums[-2])  # 45
#
# 14. Anagram Check
# def is_anagram(s1, s2):
#     return sorted(s1) == sorted(s2)
#
# print(is_anagram("listen", "silent"))  # True
#
# 15. Merge Two Dictionaries
# d1 = {"a": 1, "b": 2}
# d2 = {"b": 3, "c": 4}
# merged = {**d1, **d2}
# print(merged)  # {'a': 1, 'b': 3, 'c': 4}
#
# 16. Find Common Elements (Set Intersection)
# a = {1, 2, 3, 4}
# b = {3, 4, 5, 6}
# print(a & b)  # {3, 4}
#
# 17. List Comprehension – Squares
# squares = [x**2 for x in range(1, 6)]
# print(squares)  # [1, 4, 9, 16, 25]
#
# 18. Swap Two Numbers
# a, b = 5, 10
# a, b = b, a
# print(a, b)  # 10 5
#
# 19. OOP Example – Encapsulation
# class Employee:
#     def __init__(self, name, salary):
#         self._name = name          # protected
#         self.__salary = salary     # private
#
#     def display(self):
#         return f"Name: {self._name}, Salary: {self.__salary}"
#
# emp = Employee("Sekhar", 50000)
# print(emp.display())
#
# 20. OOP Example – Inheritance
# class Animal:
#     def speak(self):
#         return "Animal sound"
#
# class Dog(Animal):
#     def speak(self):
#         return "Bark"
# 
# dog = Dog()
# print(dog.speak())  # Bark