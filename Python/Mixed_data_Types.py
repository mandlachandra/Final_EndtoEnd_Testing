#Sum of Numbers in Mixed List
data = [1, "2", 3.5, "hello", True]
total = sum(x for x in data if isinstance(x,(int,float,bool)))
print(total)

#Concatenate Strings in Mixed List
data1 = [1, "hello", 3.5, "world", True]
result = ''.join(str(x) for x in data1 if isinstance(x,str))
print(result)

#Separate Data Types from List
data2 = [1, "a", 2.5, True, "b", 4]
ints = [x for x in data2 if isinstance(x,int)]
strings = [x for x in data2 if isinstance(x,str)]
floats = [x for x in data2 if isinstance(x,float)]
booleans = [x for x in data2 if isinstance(x,bool)]
print(ints,strings,floats,booleans)

#Count Data Types in List
data3 = [1, "a", 2.5, True, "b", 4]
from collections import Counter
types_count = Counter(type(x).__name__ for x in data3)
print(types_count)

#multiply numbers only
data4 = [1, "2", 3.5, "hi", 2]
result1 = [x*2 if isinstance(x,(int,float)) else x for x in data4]
print(result1)

#convert all elements into string
data5 =[1,2.5,True,"hello"]
result2 = [str(x) for x in data5]
print(result2)

#Reverse Strings Only in Mixed List
data6 = [1, "hello", 2.5, "world"]
result3 = [x[::-1] if isinstance(x,str) else x for x in data6]
print(result3)

#Flatten Mixed Nested Structures
data7 = [1, [2, 3], (4, 5), {6, 7}]
flat = []

for item in data7:
    if isinstance(item,(list,tuple,set)):
        flat.extend(item)
    else:
        flat.append(item)

print(flat)

#Mixed List Sorting (Numbers First, Strings Next)
data8 = [3, "apple", 1, "banana", 2]
numbers = sorted(x for x in data8 if isinstance(x,int))
strings = sorted(x for x in data8 if isinstance(x,str))
sorted_list = numbers + strings
print(sorted_list)


