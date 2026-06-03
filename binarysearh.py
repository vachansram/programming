target=34
arr=[5,12,23,34,454,656]
low,high=0,len(arr)-1
while low<=high:
    mid=(low+high)//2
    if arr[mid]==target:
        print(mid)
        break
    elif target<arr[mid]:
        high=mid-1
        break
    else:
        low=mid+1
        break
print("does not exist")
