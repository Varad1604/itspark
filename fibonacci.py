# Display Fibonacci series up to 10 terms.
# Note: The Fibonacci Sequence is a series of numbers. The next number is found by adding up the two numbers before it. 
# The first two numbers are 0 and 1. For example, 0, 1, 1, 2, 3, 5, 8, 13, 21. 
# The next number in this series above is 13+21 = 34

a=0
b=1
n=10
print(a)
print(b)
for i in range(1,9):
    c=a+b
    a=b
    b=c
    print(c)