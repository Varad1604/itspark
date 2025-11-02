# Write a program that take a user input of three angles and will find out whether it can form a triangle or not.
a=float(input("Enter Value of angle A"))
b=float(input("Enter Value of angle B"))
c=float(input("Enter Value of angle C"))

if a+b+c==180:
    print("Angles A,B and C can form a traingle")
else:
    print("It can not form a traingle")