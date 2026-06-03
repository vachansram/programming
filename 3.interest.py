def simpint(p,t,r):
    si=p*t*r/100
    return si
def compint(p,t,r):
    ci=p*(1+r/100)**t
    return ci - p

p=float(input("principle amount: "))
r=float(input("rate: "))
t=float(input("time: "))

n=int(input("1- si, 2- ci , 3-find the diff: "))

si=simpint(p,t,r)
ci=compint(p,t,r)

if n==1:
    print("si: ", si)
elif n==2:
    print("ci:" , ci)
elif n==3:
    print(ci-si)