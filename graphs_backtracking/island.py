rows=int(input())
cols=int(input())

grid=[]

print("enter grid for 0 and 1")
for i in range(rows):
    row=list(map(int,input().split()))
    grid.append(row)

visited=set()
count=0

def dfs(r,c):
    if r<0 or r>=rows or c<0 or c>=cols:
        return 
    if grid[r][c]==0 or (r,c) in visited:
        return
    visited.add((r,c))


    dfs(r-1,c)
    dfs(r+1,c)
    dfs(r,c-1)
    dfs(r,c+1)


for r in range(rows):
    for c in range(cols):
        if grid[r][c]==1 and (r,c) not in visited:
            count+=1
            dfs(r,c)
print(count)