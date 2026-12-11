a=50
b=0
while b!=a:
    b=int(input("Enter a number:"))
    if b<a:
        print("Too low")
    elif b>a:
        print("Too high")
    else:
        print("Correct!..")