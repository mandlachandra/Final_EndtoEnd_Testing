#Reverse a string
s11 = "hello"
print(s11[::-1])

s1 = "chandra"
rev = ""
for ch in s1:
    rev = ch + rev

print(rev)

#palindrome
s2 = "madam"
print(s2==s2[::-1])

#anagram
s3,s4 = "listen","silent"
print(sorted(s3)==sorted(s4))

#character frequency
s5 = "banana"
from collections import Counter
print(Counter(s5))

#capatalize first letter of word
s6 ="mandla chandra sekhar"
print(s6.title())

#longest word in a sentence
s7 = "i love my india chandra is going to rule"
words = s7.split()
print(max(words,key=len))

#first non-repeating character
s8 = "swiss"
for ch in s8:
    if s8.count(ch)==1:
        print(ch)
        break

#remove duplicates
s9 = "programming"
duplicates = ''.join(dict.fromkeys(s9))
print(duplicates)

#compress string
def compress_string(s):
    result = ""
    count = 1

    for i in range(1,len(s)):
        if s[i] == s[i-1]:
            count+=1
        else:
            result +=str(count) + s[i-1]
            count = 1

    result +=str(count) + s[-1]
    return result

print(compress_string("aaaaaaabbbbbcccdd"))

#find all sub strings
s12 = "abc"
subs = [s12[i:j] for i in range(len(s12)) for j in range(i+1,len(s12)+1)]
print(subs)

#count words in a sentence
s13 = "python is easy to learn"
print(len(s13.split()))

#find duplicates
s14 = "programming"
duplicates = {ch for ch in s14 if s14.count(ch)>1}
print(duplicates)

#maximum occuring character
s15 = "banana"
from collections import Counter
freq = Counter(s15)
print(max(freq,key=freq.get))
