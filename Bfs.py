from collections import deque

def bfs(g,s,t):
    q=deque([s])
    parent={s:None}
    while q:
        u=q.popleft()
        if u==t:
            path=[]
            while u is not None:
                path.append(u)
                u=parent[u]
            return path[::-1]
        for v in g[u]:
            if v not in parent:
                parent[v]=u
                q.append(v)
    return []

g={'A':['B','C'],'B':['A','D'],
   'C':['A','D'],'D':['B','C']}
print(bfs(g,'A','D'))