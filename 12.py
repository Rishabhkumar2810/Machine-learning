c =input("Enter the operation  that you want to perform (+, -, *, /): ")
a=int(input("Enter first number: "))
b=int(input("Enter second number: " ))
if  c=='+':
    print("The sum is: ", a+b)
elif c=='-':
    print(" The Difference is :", a-b)
elif c=='*':
    print(" The Product is :", a*b)
elif c=='/':
    if b!=0:
        print(" The Quotient is :", a/b)
    else:
        print("Error: Division by zero is not allowed.")