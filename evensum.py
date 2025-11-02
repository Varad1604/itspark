# Write a program, which will find all such numbers between 1000 and 3000 (both included) such that each digit of the number is an even number.
# The numbers obtained should be printed in a space-separated sequence on a single line.
solution = []
for i in range(1000,3001):
    s = str(i)
    for digit in s:
        digit_num = int(digit)
        if digit_num % 2 !=0:
            break
    else:    
        solution.append(i)
print(solution)