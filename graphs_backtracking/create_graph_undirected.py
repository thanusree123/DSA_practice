graph={}

def add_edge(u,v):
    if u not in graph:
         graph[u]=[]
    if v  not in graph:
        graph[v]=[]
    
    graph[u].append(v)
    graph[v].append(u)

add_edge('A','B')
add_edge('A','C')
add_edge('B','D')
print(graph)