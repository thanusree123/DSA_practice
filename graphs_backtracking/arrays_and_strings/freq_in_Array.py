n=int(input())
arr=[]
for i in range(n):
    arr.append(int(input()))
print(arr)
freq={}
for num in arr:
    if num in freq:
        freq[num]+=1
    else:
        freq[num]=1
print(freq)
5