arr=[]
n=int(input("num of nums: "))
for i in range (n):
    x=int(input("nums: "))
    arr.append(x)
print(arr)

n=len(arr)
s=0
for i in range(n):
    s=i
    for j in range (i+1,n):
        if arr[j]<arr[s]:
            s=j
    arr[i],arr[s]=arr[s],arr[i]

print(arr)

