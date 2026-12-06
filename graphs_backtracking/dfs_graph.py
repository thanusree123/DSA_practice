graph={}

def add_edge(u,v):
    if u not in graph:
        graph[u]=[]
    if v not in graph:
        graph[v]=[]

        graph[u].append(v)
        graph[v].append(u)
add_edge('A', 'B')
add_edge('A', 'C')
add_edge('B', 'D')
add_edge('B', 'E')
print(graph)

def dfs(node, visited):
    visited.add(node)
    print(node)

    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(neighbor, visited)


# Starting DFS from A
visited = set()
dfs('A', visited)


