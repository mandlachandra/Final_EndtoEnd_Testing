import re

#match
text = "Hello123"
match = re.match(r"Hello",text)
print(match.group())

#search
text1 = "abc123xyz"
result = re.search(r"\d+",text1)
print(result.group())

#findall
text2 = "abc 123 def 456"
numbers = re.findall(r"\d+",text2)
print(numbers)

#split()
text2 = "apple,banana;cherry orange"
fruits = re.split(r"[ ,;]",text2)
print(fruits)

import re
from collections import Counter


def word_frequency(text: str) -> dict:
    # Remove special characters and convert to lowercase
    cleaned = re.sub(r'[^a-zA-Z\s]', '', text).lower()

    # Split into words
    words = cleaned.split()

    # Count word frequency
    return dict(Counter(words))


# Example usage
text = "hello! Hello@ testing# Testing! one$ two*"
output = word_frequency(text)
print(output)
