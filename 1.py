import os
import sys

with  open(os.path.join(os.path.dirname(sys.argv[0]), 'input.txt')) as f:
    lines = f.readlines()

    #lines = open("input.txt").lines()
    d = dict()
    for l in lines:
        l = int(l.strip())
        if l in d:
            d[l] += 1
        else:
            d[l] = 1

    x = []
    for key, value in d.items():
        x.append((value, key))
    x.sort(reverse=True)

    print(x[0][1] * x[1][1] * x[2][1])