# n = int(input())
# arr = []

# for i in range(n):
#     value = int(input())
#     arr.append(value)

# print(arr)
n = int(input())

arr = list(map(int, input().split()))

if len(arr) != n:
    print("Invalid input")
else:
    print(arr)