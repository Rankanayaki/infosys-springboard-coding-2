Coding:
# 5) conditional statements
#1)
abb=int(input("Enter a number:"))
if abb>0:
    print("Positive num")
elif abb<0:
    print("negative num")
else:
    print("zero")
#2)
age=int(input("enter your age:"))
if age >=18:
    print("you can")
else:
    print("you can't")
#3)  
a=int(input("Enter a 1 number:"))
b=int(input("Enter a 2 number:"))
if a>b:
    print("big",a)
elif b>a:
    print("small",b)
else:
    print("equal")
#4)   
mark=int(input("enter"))
if mark>=90:
    print("grade A")
elif mark>=75:
    print("grade B")
elif mark>=50:
    print("grade C")
else:
    print("fail")
#5)    
units = int(input("Enter units: "))
if units <= 100:
    bill = units * 1
elif units <= 200:
    bill = units * 2
else:
    bill = units * 3
print("Electricity Bill =", bill)

# 6)loops
#1)
n = int(input("Enter N: "))
for i in range(1, n + 1):
    print(i)
#2)
for i in range(2, 51, 2):
    print(i)
#3)
num = int(input("Enter a number: "))
fact = 1
for i in range(1, num + 1):
    fact = fact * i
print("Factorial =", fact)
#4)
num = int(input("Enter number: "))
rev = 0
while num > 0:
    rev = rev * 10 + num % 10
    num = num // 10
print("Reversed number =", rev)
#5)
num = int(input("Enter number: "))
temp = num
rev = 0
while temp > 0:
    rev = rev * 10 + temp % 10
    temp = temp // 10
if num == rev:
    print("Palindrome")
else:
    print("Not Palindrome")
#7)Function
#1)
def add(a, b):
    return a + b
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
print("Sum =", add(x, y))
#2)
def maximum(a, b):
    if a > b:
        return a
    else:
        return b
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
print("Maximum =", maximum(x, y))
#3)
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact
num = int(input("Enter number: "))
print("Factorial =", factorial(num))
#4)
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
num = int(input("Enter number: "))
if is_prime(num):
    print("Prime")
else:
    print("Not Prime")
#5)
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
addition = a + b
subtraction = a - b
multiplication = a * b
division = a / b
print("Addition =", addition)
print("Subtraction =", subtraction)
print("Multiplication =", multiplication)
print("Division =", division)
#8)list
#1)
my_list = [10, 20, 30, 40, 50]
for i in my_list:
    print(i)
#2)
my_list = [10, 20, 30, 40, 50]
total = 0
for i in my_list:
    total += i
print("Sum =", total)
#3)
my_list = [10, 5, 30, 2, 40]
print("Largest =", max(my_list))
print("Smallest =", min(my_list))
#4)
my_list = [1, 2, 3, 2, 4, 1, 5]
new_list = list(set(my_list))
print(new_list)
#5)
todo = []
n = int(input("How many tasks: "))
for i in range(n):
    task = input("Enter task: ")
    todo.append(task)
print("To-Do List:")
for task in todo:
    print(task)
output:
Enter a number:12
Positive num
enter your age:19
you can
Enter a 1 number:12
Enter a 2 number:23
small 23
enter56
grade C
Enter units: 23
Electricity Bill = 23
Enter N: 23
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
2
4
6
8
10
12
14
16
18
20
22
24
26
28
30
32
34
36
38
40
42
44
46
48
50
Enter a number: 33
Factorial = 8683317618811886495518194401280000000
Enter number: 33
Reversed number = 33
Enter number: 12
Not Palindrome
Enter first number: 12
Enter second number: 12
Sum = 24
Enter first number: 23
Enter second number: 234
Maximum = 234
Enter number: 12
Factorial = 479001600
Enter number: 123
Not Prime
Enter first number: 432
Enter second number: 321
Addition = 753
Subtraction = 111
Multiplication = 138672
Division = 1.3457943925233644
10
20
30
40
50
Sum = 150
Largest = 40
Smallest = 2
[1, 2, 3, 4, 5]
How many tasks: 1
Enter task: 2
To-Do List:
2

=== Code Execution Successful ===
