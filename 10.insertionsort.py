arr = [8, 7, 13, 1, -9, 4]
n=len(arr)
print(arr)
for i in range(1, n):
    for j in range(i-1, -1, -1):
        if arr[j]>arr[j+1]:
            arr[j],arr[j+1]=arr[j+1],arr[j]

print(arr)