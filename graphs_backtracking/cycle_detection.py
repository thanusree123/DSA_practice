n=int(input())
m=int(input())

graph ={i:[] for i in range(n)}
for i in range(m):
    u,v=map(int,input("enter edge ").split())
    graph[u].append(v)
    graph[v].append(u)

visited=set()

def dfs(node,parent):
    visited.add(node)
    for neighbour in graph[node]:

        if neighbour not in visited:
            if dfs(neighbour,node):
                return True
        elif neighbour!=parent:
            return True
    return False

has_cycle=False
for node in range(n):
    if node not in visited:
        if dfs(node,-1):
            has_cycle=True
            break
if has_cycle:
    print("cycle")
else:
    print("not cycle")

