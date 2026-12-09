arr=[10,20,30,40]
# arr.reverse()
# print(arr)

# rev=arr[::-1]
# print(rev)

left=0
right=len(arr)-1
while left<=right:
    arr[left],arr[right]=arr[right],arr[left]
    left+=1
    right-=1
print(arr)



