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

n = int(len(g) ** 0.5)
print(n)

d1 = []
d2 = []
d3 = []

d_main = []

for c in corners:
    d = bfs(c)

    for w in d:
        if w == 1:
            d1.append(d[w])
        elif w == 2:
            d2.append(d[w])
        elif w == 3:
            d3.append(d[w])
        elif w == 2026:
            d_main.append(d[w])

print(d1, d2, d3, d_main)
d = [d1, d2, d3, d_main]

for dd in d:
    print((dd[0] + dd[2] - 40) // 2, (dd[2] + dd[1] - 40) // 2)





