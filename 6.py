def average():
    a=int(input("Enter first number"))
    b=int(input("Enter second number"))
    c=int(input("Enter third number"))
    s=(a+b+c)/3
    return s
sum=average()
print(sum)
def fact(n):
    f=1
    for i in range(1,n+1):
        f*=i
    return f
a=fact(5)
print(a)