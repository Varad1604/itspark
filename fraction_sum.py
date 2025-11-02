# Given 2 fractions, find the sum of those 2 fractions.
# Take the numerator and denominator values of the fractions from the user.
a=int(input("Enter numerator of first fraction: "))
b=int(input("Enter denominator of first fraction: "))
c=int(input("Enter numerator of second fraction: "))
d=int(input("Enter denominator of second fraction: "))
sum_num=((a*d)+(b*c)) 
sum_deno=(b*d)
fraction_sum=sum_num/sum_deno
print("Sum of two fractions is ",fraction_sum)