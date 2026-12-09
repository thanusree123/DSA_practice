n=int(input())
m=int(input())

graph={i:[] for i in range (n)}
for i in range(m):
    u,v=map(int,input("enter edges").split())
    graph[u].append(v)
    graph[v].append(u)

visited=set()
count=0
def dfs(node):
    visited.add(node)

    for neighbour in graph[node]:
        if neighbour not in visited:
           dfs(neighbour)
for node in range(n):
    if node not in visited:
        count+=1
        dfs(node)
print(count)
