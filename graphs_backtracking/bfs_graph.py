from collections import deque
graph={}
def add_edge(u,v):
    if u not in graph:
         graph[u]=[]
    if v  not in graph:
        graph[v]=[]
    
    graph[u].append(v)
    graph[v].append(u)

add_edge('A', 'B')
add_edge('A', 'C')
add_edge('A','B')
add_edge('C','D')
print(graph)

def bfs(start):
    visited=set()
    queue=deque()
    
    visited.add(start)
    queue.append(start)

    while queue:
        node=queue.popleft()
        print(node)

        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
bfs('A')

