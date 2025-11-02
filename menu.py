# Write a menu-driven program -
# 1.cm to ft
# 2.km to miles
# 3.USD to INR
# 4.exit

while True:
    choice=int(input("Enter Your Choice"
    "1.cm to ft"
    "2.km to miles"
    "3.USD to INR"
    "4.exit"))

    if choice==1:
        cm=float(input("Enter length in centimeters: "))
        feet=cm/30.48
        print(cm," centimeters is",feet,"feet")
    elif choice==2:
        km=float(input("Enter distance in kilometers: "))
        mile=km*0.621
        print(km," kilometers is ",mile," miles")
    elif choice==3:
        usd=float(input("Enter USD amount: "))
        rupees=usd*88.74
        print(usd," US Dollars is ",rupees," rupees")
    elif choice==4:
        print("Exit Program")
        break
    else:
        print("Enter valid number")

