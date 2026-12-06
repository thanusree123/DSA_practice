vertices=['A','B','C','D']
n=len(vertices)
matrix=[[0]*n for i in range(n)]

def add_edge(u,v):
    i=vertices.index(u)
    j=vertices.index(v)
    matrix[i][j]=1
    matrix[j][i]=1

add_edge('A','B')
add_edge('A','C')
add_edge('B','D')
for row in matrix:
    print(row)
