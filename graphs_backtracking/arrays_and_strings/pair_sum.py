n=int(input())
arr=list(map(int,input().split()))
target=int(input())

if len(arr)!=n:
    print("invalid")
else:
    left=0
    right=n-1
    found=False

    while left<right:
        total=arr[left]+arr[right]

        if total==target:
            print("Pair found",arr[left],arr[right])
            found=True

            left+=1
            right-=1

        elif total<target:
            left+=1
        else:
            right-=1
    if not found:
        print("pair found")
