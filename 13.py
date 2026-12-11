a=int(input("Enter first number: "))
def is_prime(a):
    if a<=1:
        return False
    for i in range(2,a//2):
        if a%i==0:
            return False
    return True
ans=is_prime(a)
print(ans)