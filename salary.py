# Write a program that will give you in hand monthly salary after deduction on CTC - HRA(10%), DA(5%), PF(3%) and taxes deduction as below:
# Salary(Lakhs) : Tax(%)

# Below 5 : 0%
# 5-10 : 10%
# 10-20 : 20%
# aboove 20 : 30%

salary=float(input("Enter Your CTC: "))
hra=salary*0.1
print(hra)
da=salary*0.05
print(da)
pf=salary*0.03
print(pf)
if salary>0 and salary<500000:
    tax=salary*0
    print(tax)
elif salary>=500000 and salary<1000000:
    tax=salary*0.1
    print(tax)
elif salary>=1000000 and salary<2000000:
    tax=salary*0.2
    print(tax)
else:
    tax=salary*0.3
    print(tax)

netsalary=salary-(hra+da+pf+tax)
month_sal=netsalary/12
print("Your Monthly salary is ", month_sal," and net annual salary is ",netsalary)