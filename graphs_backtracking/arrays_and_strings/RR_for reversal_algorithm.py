def reverse(arr,left,right):
    while left<right:
        arr[left],arr[right]=arr[right],arr[left]
        left+=1
        right-=1

n=int(input())
arr=list(map(int,input().split()))
k=int(input())

if len(arr)!=n:
    print("invlaid")
elif n==0:
    print("no elements")
else:
    k=k%n
    reverse(arr,0,n-k-1)
    reverse(arr,n-k,n-1)
    reverse(arr,0,n-1)
    print(arr)
