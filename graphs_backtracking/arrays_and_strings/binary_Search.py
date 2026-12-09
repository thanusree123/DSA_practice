arr=[10, 20, 30, 40, 50, 60, 70]
target=60

low=0
high=len(arr)-1

while low<=high:
    mid=low+(high-low)//2

    if arr[mid]==target:
        print("element found arr mid",mid)
        break
    elif arr[mid]<target:
        low=mid+1
    else:
        high=mid-1
else:
    print("element not found")

