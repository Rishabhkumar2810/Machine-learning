salary=int(input("Enter the salary"))
if salary<30000:
    print(f"The tax of salary is : {(5*salary)/100}")
elif salary>=30000 and salary<=70000:
    print(f"The tax of the salary is :{(15*salary)/100}")
else:
    print(f"The tax of the salary is :{(25*salary)/100}")