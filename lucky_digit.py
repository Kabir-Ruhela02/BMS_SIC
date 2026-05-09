number=int(input("Enter number: "))
def sm_digits(n):
    sm=0
    n=str(n)
    for i in n:
        sm+=int(i)
    return sm

def l_digit(n):
    while len(str(n))!=1:
        n=sm_digits(n)
    return n
print("Lucky digit:",l_digit(number))


