#reverse a list
nums = [1,2,3,4,5]
print(nums[::-1])

#using loop
num = [1,3,5,7,9]
rev = []
for i in range(len(num)-1,-1,-1):
    rev.append(num[i])

print(rev)

#merge 2 sorted list
a = [1,3,5]
b = [2,4,6]
merged = sorted(a+b)
print(merged)

#Find all pairs that sum to target
li = [2,4,6,9,1,8]
target = 10
pairs = [(x,y) for i,x in enumerate(li) for y in li[i+1:] if x+y==target]
print(pairs)

#flatten a nested list
# def flatten_list(nested_list):
