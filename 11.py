# Design a program to continuously input a number from user & print if it is
# positive or negative until the user enters “Quit”.
while True:
    num=input("Enter a number (or type 'Quit' to exit): ")
    if num.lower() == "quit":
        break
    try:
        number = float(num)
        if number > 0:
            print(f"{number} is positive.")
        elif number < 0:
            print(f"{number} is negative.")
        else:
            print("The number is zero.")
    except ValueError:
        print("Invalid input. Please enter a valid number.")