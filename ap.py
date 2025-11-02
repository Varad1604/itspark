# Given the first 2 terms of an Arithmetic Series.Find the Nth term of the series.
#  Assume all inputs are provided by the user.
a=int(input("Enter first term of AP"))
b=int(input("Enter second term of AP"))
n=int(input("Enter the value of n"))
d=b-a
nth=a+(n-1)*d
print("The nth term of the AP is", nth)