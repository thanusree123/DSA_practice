
n = int(input("Enter number of elements: "))
arr = list(map(int, input("Enter elements: ").split()))

if len(arr) != n:
    print("Invalid input")

elif n == 0:
    print("Array is empty")

else:
    i = 0

    for j in range(1, n):

        if arr[i] != arr[j]:
            i += 1
            arr[i] = arr[j]

    print("Array after removing duplicates:", arr[:i+1])
    print("Number of unique elements:", i + 1)
