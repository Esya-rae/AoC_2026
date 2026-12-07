from collections import deque

def bfs(v):
    q = deque()
    q.append(v)
    dist = dict()
    dist[v] = 0

    while q:
        v = q.popleft()
        for w in g[v]:
            if w in dist:
                continue
            dist[w] = dist[v] + 1
            q.append(w)

    return dist


f = open("input6.txt", "r")
lines = f.readlines()

corners = []
g = dict()
for line in lines:
    line = line.strip()
    v = line.split("-")
    w = int(v[0])
    ws = list(map(int, v[1].split(',')))
    if w in g:
        x = g[w]
        for i in ws:
            x.append(i)
        g[w] = x
    else:
        g[w] = ws
    for w2 in ws:
        if w2 in g:
            x = g[w2]
            x.append(w)
            g[w2] = x
        else:
            g[w2] = [w]

for i in g:
    if len(g[i]) == 2:
        corners.append(i)

print(corners)

print(len(g))
n = int(len(g) ** 0.5)
print(n)

d = bfs(corners[0])
s = set()


for w in d:
    if d[w] == (n - 1) and len(g[w]) == 4:
        s.add(w)

d = bfs(corners[1])
s2 = set()

for w in d:
    if d[w] == (n - 1) and len(g[w]) == 4:
        s2.add(w)

d = bfs(corners[2])
s3 = set()

for w in d:
    if d[w] == (n - 1) and len(g[w]) == 4:
        s3.add(w)

res = s.intersection(s2)
res = res.intersection(s3)
print(res)


