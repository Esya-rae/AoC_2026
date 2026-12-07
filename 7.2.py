import sys
sys.setrecursionlimit(10**9)

from collections import deque

def find(x):
    print(x)
    visited.add(x)
    if x in coords:
        return coords[x]
    else:
        for w in graph[x]:
            if type(w) == str:
                if w not in visited or w in coords:
                    a = find(w)
                    if a:
                        if x in moves:
                            for q, c in moves[x]:
                                if q == w:
                                    coords[x] = [(a[0] + c[0]), (a[1] + c[1])]
                                    return (a[0] + c[0]), (a[1] + c[1])
                        else:
                            for q, c in moves[w]:
                                if q == x:
                                    coords[x] = [(a[0] - c[0]), (a[1] - c[1])]
                                    return (a[0] - c[0]), (a[1] - c[1])
            else:
                w, v = w
                if (w not in visited or w in coords) and (v not in visited or v in coords):
                    a = find(w)
                    b = find(v)
                    if a and b:
                        if x in betweens:
                            for q1, q2 in betweens[x]:
                                if q1 == w and q2 == v or q1 == v and q2 == w:
                                    coords[x] = [(a[0] + b[0]) // 2, (a[1] + b[1]) // 2]
                        if x not in coords and v in betweens:
                            for q1, q2 in betweens[v]:
                                if q1 == w and q2 == x or q1 == x and q2 == w:
                                    coords[x] = [2 * b[0] - a[0], 2 * b[1] - a[1]]
                        if x not in coords and w in betweens:
                            for q1, q2 in betweens[w]:
                                if q1 == v and q2 == x or q1 == x and q2 == v:
                                    coords[x] = [2 * a[0] - b[0], 2 * a[1] - b[1]]
                        return coords[x][0], coords[x][1]


def find_refactor():
    for v in graph:
        if v not in betweens:
            continue
        d = dict()
        for a, b in betweens[v]:
                if a in d and b not in d[a]:
                    if not ((b, d[a][0]) in sames or (d[a][0], b) in sames):
                        return b, d[a][0]
                elif b in d and a not in d[b]:
                    if not ((a, d[b][0]) in sames or (d[b][0], a) in sames):
                        return a, d[b][0]
                if a in d:
                    x = d[a]
                    x.append(b)
                    d[a] = x
                else:
                    d[a] = [b]
                if b in d:
                    x = d[b]
                    x.append(a)
                    d[b] = x
                else:
                    d[b] = [a]


def find_refactor2():
    for v in graph:
        if v not in moves:
            continue
        for x, c in moves[v]:
            for x2, c2 in moves[v]:
                if c == c2 and x != x2 and ((x, x2) not in sames and (x2, x) not in sames):
                    sames.add((x, x2))
            if x in moves:
                for x2, (c1, c2) in moves[x]:
                    if -c1 == c[0] and -c2 == c[1] and x2 != v and (v, x2) not in sames and (x2, v) not in sames:
                        sames.add((x2, v))







f = open("input.txt", "r")
lines = f.readlines()

graph = dict()
coords = dict()
betweens = dict()
moves = dict()
visited = set()


for line in lines:
    line = line.strip().split()
    if len(line) == 4:
        coords[line[0]] = (list(map(int, line[-1].split(','))))
    elif len(line) == 6:
        if line[0] in betweens:
            x = betweens[line[0]]
            x.append((line[-3], line[-1]))
            betweens[line[0]] = x
        else:
            betweens[line[0]] = [(line[-3], line[-1])]
        if line[0] in graph:
            x = graph[line[0]]
            x.append((line[-3], line[-1]))
            graph[line[0]] = x
        else:
            graph[line[0]] = [(line[-3], line[-1])]

        if line[-1] in graph:
            x = graph[line[-1]]
            x.append((line[0], line[-3]))
            graph[line[-1]] = x
        else:
            graph[line[-1]] = [(line[0], line[-3])]

        if line[-3] in graph:
            x = graph[line[-3]]
            x.append((line[0], line[-1]))
            graph[line[-3]] = x
        else:
            graph[line[-3]] = [(line[0], line[-1])]
    elif len(line) == 5:
        if line[0] in graph:
            x = graph[line[0]]
            x.append(line[-1])
            graph[line[0]] = x
        else:
            graph[line[0]] = [line[-1]]

        if line[-1] in graph:
            x = graph[line[-1]]
            x.append(line[0])
            graph[line[-1]] = x
        else:
            graph[line[-1]] = [line[0]]

        if line[0] in moves:
            x = moves[line[0]]
            x.append((line[-1], list(map(int, line[2].split(',')))))
            moves[line[0]] = x
        else:
            moves[line[0]] = [(line[-1], list(map(int, line[2].split(','))))]


same = dict()
sames = set()
find_refactor2()
print(sames)
a, b = find_refactor()
while a:
    a, b = a
    # print(a, b)
    sames.add((a, b))
    if a in same:
        x = same[a]
        x.append(b)
        same[a] = [b]
    else:
        same[a] = [b]
    if b in same:
        x = same[b]
        x.append(a)
        same[b] = [a]
    else:
        same[b] = [a]
    a = find_refactor()

print(sames)

for a, b in sames:
    x = graph[a]
    x.append(b)
    graph[a] = x

    x = graph[b]
    x.append(a)
    graph[b] = x

    if a in moves:
        x = moves[a]
        x.append((b, [0, 0]))
        moves[a] = x
    else:
        moves[a] = [(b, [0, 0])]

print(find('X'))
print(len(coords))

print(len(visited))
print(len(graph))