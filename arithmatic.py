# Problem Statement:
# Write a Python program that accepts two integer numbers as input and performs the following operations:

# Calculate their sum.
# Calculate their difference.
# Calculate their product.
# Calculate their quotient (floating-point division).
# Calculate their remainder (using the modulus operator).
# The program should store the results of each operation in separate variables and then print out the results.

# Input:
# Two integers, a and b (where a and b are provided by the user).
# Output:
# The sum of a and b.
# The difference of a and b.
# The product of a and b.
# The quotient of a divided by b (floating-point division).
# The remainder when a is divided by b.

def airthmetic():
    a = int(input("Enter first number: "))
    b = int(input("Enter Second number: "))

    sum = a+b
    difference = a-b
    product = a*b
    quotient=a/b
    remainder=a%b

    print(f"""
     Sum: {sum}
     difference: {difference}
     product: {product}
     quotient: {quotient}
     remainder: {remainder}""")
    
airthmetic()