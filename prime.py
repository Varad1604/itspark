# Write a program to print whether a given number is a prime number or not
import math
a =int(input("Enter a number: "))

for i in range(2,int(math.sqrt(a)+1)):
    if a%i == 0:
        print("Not prime!")
        break
else:
    print("Prime")    