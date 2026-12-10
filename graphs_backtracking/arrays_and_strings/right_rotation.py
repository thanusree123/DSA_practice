# n=int(input())
# arr=list(map(int,input().split()))
# if len(arr)!=n:
#     print("invalid")
# elif(n==0):
#     print("Arr empty")
# else:
#     temp =arr[n-1]
#     for i in range(n-1,0,-1):
#         arr[i]=arr[i-1]
#     arr[0]=temp
# print(arr)


n = int(input("Enter number of elements: "))
arr = list(map(int, input("Enter elements: ").split()))
k = int(input("Enter rotation count: "))

if len(arr) != n:
    print("Invalid input")

elif n == 0:
    print("Array is empty")

else:
    k = k % n

    temp = arr[:k]

    for i in range(n - k):
        arr[i] = arr[i + k]

    for i in range(k):
        arr[n - k + i] = temp[i]

    print("After left rotation:", arr)
