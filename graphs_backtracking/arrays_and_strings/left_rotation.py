n=int(input())
arr=list(map(int,input().split()))

if len(arr)!=n:
    print("invalid input")
elif(n==0):
    print("arr is empty")
else:
    temp=arr[0]
    for i in range(n-1):
        arr[i]=arr[i+1]
    arr[n-1]=temp
    print(arr)