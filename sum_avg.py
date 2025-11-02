# Write a program that keeps on accepting a number from the user until the user enters Zero. Display the sum and average of all the numbers.
number = int(input("Enter a number :"))
sum=number
i=1
if number ==0:
    print("first number should be non zero!")
else:
    while number!=0:
        number = int(input("Enter a number :"))
        if number ==0:
            continue
        i=i+1
        sum=sum+number
        average=sum/i
    else:
        average=sum/i
        print("Sum is ", sum, "and average is", average)
