# 1.Word Frequency Counter with File Handling + Dict + Regex
import re
from collections import Counter


def word_frequency(file_path):
    with open(file_path, "r") as f:
        text = f.read()

    # Clean text using regex
    cleaned = re.sub(r'[^a-zA-Z\s]', '', text).lower()
    words = cleaned.split()

    return dict(Counter(words))


# Example
output = word_frequency("sample.txt")
print(output)

# Concepts used: FileHandling + Regex + Dict / Counter + Function.

# 2. Student Class with OOP + List + Dict
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

# Using list and dict
students = [
    Student("Alice", [85, 90, 95]),
    Student("Bob", [70, 80, 75])
]

report = {s.name: s.average() for s in students}
print(report)

# Concepts used: OOP + Lists + Dict Comprehension.
#
# 3. Employee Management(OOP + Inheritance + File Handling)

class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def get_details(self):
        return f"{self.emp_id}, {self.name}, {self.salary}"


class Manager(Employee):  # Inheritance
    def __init__(self, emp_id, name, salary, department):
        super().__init__(emp_id, name, salary)
        self.department = department

    def get_details(self):
        return super().get_details() + f", Dept: {self.department}"


# Write employee details into a file
employees = [
    Manager(101, "John", 80000, "IT"),
    Employee(102, "Jane", 60000, "HR")
]

with open("employees.txt", "w") as f:
    for emp in employees:
        f.write(emp.get_details() + "\n")

# Concepts used: OOP + Inheritance + File Handling.

# 4.API Data Handling(Requests + JSON + Loops)
import requests

url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    # Count posts per userId
    user_posts = {}
    for post in data:
        user_posts[post['userId']] = user_posts.get(post['userId'], 0) + 1

    print(user_posts)

# Concepts used: APICalls + JSON Parsing + Dict.

# 5.Palindrome Words
# from File (File Handling + Functions + Loops)

def is_palindrome(word):
    return word == word[::-1]


with open("words.txt", "r") as f:
    words = f.read().split()

palindromes = [w for w in words if is_palindrome(w.lower())]
print("Palindromes:", palindromes)

# Concepts used: FileHandling + Functions + ListComprehension + String slicing.