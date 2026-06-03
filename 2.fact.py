def fact(n):
    return 1 if n==1 or n==0 else n*fact(n-1)
    
def sum(n):
    return 0 if n==0 else n+sum(n-1)
n=int(input("n: "))
opt=int(input("press 1 - factorial, 2 - sum,  3 - exit: "))
if opt==1:
    print(fact(n))
elif opt==2:
    print(sum(n))