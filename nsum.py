# Take a user input as integer N. Find out the sum from 1 to N. If any number if divisible by 5, then skip that number. 
# And if the sum is greater than 300, don't need to calculate the sum further more.'
# ' Print the final result. And don't use for loop to solve this problem.

#take input
N=int(input("Enter any number "))
sum=0
while sum<300 and N>=1:
    if N%5==0:
        continue
    sum+=N
    N=N-1
    

print(sum)