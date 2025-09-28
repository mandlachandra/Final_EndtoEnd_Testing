#sort a list of integers
num = [10,1,3,50,21,19]
print(sorted(num)) #ascending
print(sorted(num,reverse=True))

#sort a string alphabetically
s = "python"
print(''.join(sorted(s)))

#sort a list of string by length
li = ["fig","mango","apples","watermelon"]
print(sorted(li,key=len))

#sort a tuple
lst = (8,5,1,3,6)
print(sorted(lst))

#sort a set
s = {32,1,3,53,56}
print(sorted(s))

#sort a dictionary by keys
d = {"c":10,"b":20,"a":30}
print(sorted(d))
print(sorted(d.items()))
print(sorted(d.items(),key=lambda x:x[1]))

#sort list of tuples
pairs = [(1,3),(2,2),(3,1)]
print(sorted(pairs,key=lambda x : x[1]))

#sort mixed case strings
words = ["apple","Apple","fig","Banana"]
print(sorted(words,key=str.lower))