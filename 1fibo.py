def fibo(n):
    n1=0
    n2=1
    
    for i in range(n):
        print(n1,end="   ")
        n1,n2=n2,n1+n2

n=int(input("num of nums: "))
fibo(n)
