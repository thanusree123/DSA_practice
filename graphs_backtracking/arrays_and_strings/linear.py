n=int(input())
arr=[]
for i in range(n):
    arr.append(int(input()))
target=int(input())
found=False

for i in range(n):
    if arr[i]==target:
        print("element found",i)
        found=True
        break
if not found:
    print("element not found")
    
