import heapq
n=int(input())
m=int(input())

graph={i:[] for i in range(n)}
for i in range(m):
    u,v,w=map(int,input().split())
    graph[u].append((v,w))
    graph[v].append((u,w))

source=int(input())
distance=[float('inf')]*n
distance[source]=0

pq=[(0,source)]

while pq:
    dist,node=heapq.heappop(pq)
    if dist>distance[node]:
        continue

    for neighbour,weight in graph[node]:
        new_dist=dist+weight
        if new_dist<distance[neighbour]:
            distance[neighbour]=new_dist
            heapq.heappush(pq,(new_dist,neighbour))
print("shorest distance")

for i in range(n):
    if [i]==float('inf'):
        print(i," : unreachable")
    else:
        print(i,":",distance[i])

