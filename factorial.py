# find the factorial of a given number.
# Write a program to use the loop to find the factorial of a given number.
# The factorial (symbol: !) means to multiply all whole numbers from the chosen number down to 1.

a=int(input("Enter any natural number: "))
total=1
while a>=1:
    total*=a
    a=a-1
print(total)