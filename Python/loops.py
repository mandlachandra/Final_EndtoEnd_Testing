#1. Sum of first N natural numbers
n =10
total = 0
for i in range(1,n+1):
    total += i
print("sum",total)

#2. Factorial of a number
def factorial(n):
    if n==1:
        return 1
    return n * factorial(n-1)

print(factorial(5))

#3. Reverse a number
num =123456
rev =0
while num>0:
    rev = rev*10 + num%10
    num//=10
print(rev)

#4.Print multiplication table
num =6
for i in range(1,11):
    print(f"{num} * {i} = {num*i}")

#count digits in a number
n = 123456
count =0
while n>0:
    n//=10
    count+=1

print("digits=",count)

#sum of digits
num = 987
sum =0
while num>0:
    sum +=num %10
    num //= 10

print("sum=",sum)


