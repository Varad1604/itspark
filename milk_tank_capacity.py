# Given the height, width and breadth of a milk tank, you have to find out how many glasses of milk can be obtained? Assume all the inputs are provided by the user.
# Input:
# Dimensions of the milk tank
# H = 20cm, L = 20cm, B = 20cm

h=int(input("Enter height of milk tank in centimeteres :"))
w=int(input("Enter width of milk tank in centimeteres :"))
b=int(input("Enter breadth of milk tank in centimeteres :"))
capacity=(h*w*b)
print("The capacity of the milk tank is",capacity,"cubic centimeters")