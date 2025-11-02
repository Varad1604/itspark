# Calculate the angle between the hour hand and minute hand.
# Note: There can be two angles between hands; we need to print a minimum of two. 
# Also, we need to print the floor of the final result angle. 
# For example, if the final angle is 10.61, we need to print 10.

# Input:
# H = 9 , M = 0
# Output:
# 90
# Explanation:
# The minimum angle between hour and minute hand when the time is 9 is 90 degress.
# Angle=mod((30*h)-(5.5*m))
hour = float(input("Enter time at hour hand: "))
minute = float(input("Enter time at minute hand: "))
angle=abs((30*hour)-(5.5*minute))
reflexangle=360 - angle
print(int(min(angle,reflexangle)))