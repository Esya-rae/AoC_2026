import os
import sys
seed = "ntrhmspbn"
p = seed
start = 1383
length = 16
i = 1


while len(p) < start + length:
    p = p + p[2 * i:i - 1:-1]
    i += 1

p1 = p[start:start + length]
print(len(p1))
print(p[start- 1:start + length - 1])