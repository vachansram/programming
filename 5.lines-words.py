fname=input("fname: ")
l=w=c=0

with open(fname,"r") as f:
    for line in f:
        l=l+1
        c=c+len(line)
        w=w+len(line.split())

print(l,c,w)