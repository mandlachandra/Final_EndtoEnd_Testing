# # 1. What is a String?
# #
# # A string is a sequence of characters.
# #
# # In Python:
# #
# # s = "Lucid Motors"
# #
# #
# # Strings are:
# #
# # Immutable → once created, cannot be modified in place.
# #
# # Ordered → indexing and slicing are supported.
# #
# # Iterable → can loop through characters.
# #
# # 🔹 2. String Operations
# # Operation	Example	Output
# # Indexing	s[0]	"L"
# # Slicing	s[0:5]	"Lucid"
# # Concatenation	"Lucid" + " Motors"	"Lucid Motors"
# # Repetition	"Hi" * 3	"HiHiHi"
# # Membership	"L" in s	True
# # Length	len(s)	12
# # 🔹 3. Common String Methods
# # s = "  lucid motors  "
# # print(s.strip())        # remove spaces
# # print(s.lower())        # lowercase
# # print(s.upper())        # uppercase
# # print(s.title())        # Title Case
# # print(s.replace("motors", "dreams"))  # lucid dreams
# # print(s.split())        # ['lucid', 'motors']
# # print("-".join(["Lucid","Motors"]))  # Lucid-Motors
# #
# # 🔹 4. Algorithmic Ways to Handle String Problems
# #
# # When given a string problem, follow these approaches:
# #
# # 1️⃣ Traversal
# #
# # Loop through each character:
# #
# # for ch in "Lucid":
# #     print(ch)
# #
# # 2️⃣ Slicing (Substrings)
# # s = "Lucid"
# # print(s[::-1])   # reverse
# # print(s[1:4])    # substring "uci"
# #
# # 3️⃣ Hashing (Frequency/Count)
# # from collections import Counter
# # print(Counter("Lucid Motors"))
# #
# # 4️⃣ Two-Pointer Technique (Palindrome, Reverse)
# # def is_palindrome(s):
# #     left, right = 0, len(s)-1
# #     while left < right:
# #         if s[left] != s[right]:
# #             return False
# #         left += 1; right -= 1
# #     return True
# #
# # 5️⃣ Sliding Window (Substrings)
# #
# # 👉 Used for longest substring problems.
# #
# # def longest_unique_substring(s):
# #     seen = set()
# #     left = 0
# #     max_len = 0
# #     for right in range(len(s)):
# #         while s[right] in seen:
# #             seen.remove(s[left]); left += 1
# #         seen.add(s[right])
# #         max_len = max(max_len, right-left+1)
# #     return max_len
# #
# # print(longest_unique_substring("abcabcbb"))  # 3 ("abc")
# #
# # 🔹 5. Common Interview String Problems
# #
# # Reverse a string
# #
# # Check palindrome
# #
# # Find anagram
# #
# # Count vowels/consonants
# #
# # First unique character
# #
# # Longest substring without repeating characters
# #
# # String compression ("aaabb" → "a3b2")
# #
# # Remove duplicates
# #
# # Find all permutations of a string
# #
# # Pattern matching (regex)
# #
# # 🔹 6. Real-World Applications of Strings
# #
# # Data parsing → logs, configs, CSVs.
# #
# # Validation → emails, passwords, VIN numbers (like Lucid Motors 🚗).
# #
# # Searching & Matching → keywords in large text.
# #
# # Text analytics → word frequency, NLP preprocessing.
# #
# # Automation → handling test data, JSON/XML responses.
#
# 1. Reverse a String
#
# Problem: Reverse the input string.
#
# def reverse_string(s: str) -> str:
#     return s[::-1]   # slicing
#
# print(reverse_string("Lucid"))  # dicuL
#
#
# 🟢 Concept: Slicing / Two-pointer.
# 🟢 Complexity: O(n).
#
# ✅ 2. Check Palindrome
#
# Problem: Check if a string reads the same forwards & backwards.
#
# def is_palindrome(s: str) -> bool:
#     s = s.lower().replace(" ", "")
#     return s == s[::-1]
#
# print(is_palindrome("Madam"))   # True
# print(is_palindrome("Hello"))   # False
#
#
# 🟢 Concept: Reverse comparison.
# 🟢 Complexity: O(n).
#
# ✅ 3. Count Vowels and Consonants
# def count_vowels_consonants(s: str):
#     vowels = "aeiouAEIOU"
#     v, c = 0, 0
#     for ch in s:
#         if ch.isalpha():
#             if ch in vowels:
#                 v += 1
#             else:
#                 c += 1
#     return v, c
#
# print(count_vowels_consonants("Lucid Motors"))  # (4, 6)
#
#
# 🟢 Concept: Iteration + condition.
# 🟢 Complexity: O(n).
#
# ✅ 4. Find Anagram
# def is_anagram(s1: str, s2: str) -> bool:
#     return sorted(s1) == sorted(s2)
#
# print(is_anagram("listen", "silent"))  # True
# print(is_anagram("lucid", "dream"))    # False
#
#
# 🟢 Concept: Sorting / frequency.
# 🟢 Complexity: O(n log n).
#
# ✅ 5. First Non-Repeating Character
# def first_unique_char(s: str):
#     freq = {}
#     for ch in s:
#         freq[ch] = freq.get(ch, 0) + 1
#     for ch in s:
#         if freq[ch] == 1:
#             return ch
#     return None
#
# print(first_unique_char("aabbcde"))  # c
#
#
# 🟢 Concept: Dictionary for counts.
# 🟢 Complexity: O(n).
#
# ✅ 6. Longest Substring Without Repeating Characters
# def longest_unique_substring(s: str) -> int:
#     seen, left, max_len = set(), 0, 0
#     for right in range(len(s)):
#         while s[right] in seen:
#             seen.remove(s[left]); left += 1
#         seen.add(s[right])
#         max_len = max(max_len, right-left+1)
#     return max_len
#
# print(longest_unique_substring("abcabcbb"))  # 3 ("abc")
#
#
# 🟢 Concept: Sliding Window.
# 🟢 Complexity: O(n).
#
# ✅ 7. Word Frequency Counter
# from collections import Counter
#
# def word_frequency(s: str):
#     return dict(Counter(s.split()))
#
# print(word_frequency("lucid is innovative and lucid is electric"))
# # {'lucid': 2, 'is': 2, 'innovative': 1, 'and': 1, 'electric': 1}
#
#
# 🟢 Concept: Hashing with Counter.
# 🟢 Complexity: O(n).
#
# ✅ 8. String Compression (Run-Length Encoding)
# def compress_string(s: str) -> str:
#     result = []
#     count = 1
#     for i in range(1, len(s)):
#         if s[i] == s[i-1]:
#             count += 1
#         else:
#             result.append(s[i-1] + str(count))
#             count = 1
#     result.append(s[-1] + str(count))
#     return "".join(result)
#
# print(compress_string("aaabbc"))  # a3b2c1
#
#
# 🟢 Concept: Iteration + count.
# 🟢 Complexity: O(n).
#
# ✅ 9. Remove All Duplicates
# def remove_duplicates(s: str) -> str:
#     result = ""
#     for ch in s:
#         if ch not in result:
#             result += ch
#     return result
#
# print(remove_duplicates("aabbccdde"))  # abcde
#
#
# 🟢 Concept: Preserve order + uniqueness.
# 🟢 Complexity: O(n²) naive → can optimize with set.
#
# ✅ 10. Check if Substring Exists
# def is_substring(s: str, sub: str) -> bool:
#     return sub in s
#
# print(is_substring("Lucid Motors", "Motors"))  # True
# print(is_substring("Lucid Motors", "Tesla"))   # False
#
# 
# 🟢 Concept: Built-in operator in.
# 🟢 Complexity: O(n*m).
#
# 🚀 Summary (Interview-Ready Checklist)
#
# ✔ Reverse string
# ✔ Palindrome check
# ✔ Count vowels/consonants
# ✔ Anagram check
# ✔ First non-repeating char
# ✔ Longest substring (sliding window)
# ✔ Word frequency (hashing)
# ✔ String compression
# ✔ Remove duplicates
# ✔ Substring check