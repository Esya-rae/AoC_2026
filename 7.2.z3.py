from z3 import *

s = z3.Solver()
v = {}
def var(n):
    return (v.setdefault(n + "_x", z3.Real(n + "_x")),
             v.setdefault(n + "_y", z3.Real(n + "_y")))


f = open("input.txt", "r")
lines = f.readlines()
for line in lines:
    line = line.strip().split()
    if len(line) == 4:
        x, y = map(int, line[-1].split(','))
        nx, ny = var(line[0])
        s.add(nx == x, ny == y)
    elif len(line) == 6:
        nx, ny = var(line[0])
        ax, ay = var(line[-1])
        bx, by = var(line[-3])

        s.add(nx == (ax + bx) / 2, ny == (ay + by) / 2)

    elif len(line) == 5:
        x, y = list(map(int, line[2].split(',')))
        nx, ny = var(line[0])
        ox, oy = var(line[-1])
        s.add(nx == ox + x, ny == oy + y)


s.check()
m = s.model()
print(m[v["X_x"]], m[v["X_y"]], sep=',')