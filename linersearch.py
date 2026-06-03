arr=[]
n=int(input("num of nums: "))
for i in range(n):
    x=int(input("nums: "))
    arr.append(x)
target=int(input("target: "))

n=len(arr)

for i in range (n):
    if target == arr[i]:
        print(i+1)