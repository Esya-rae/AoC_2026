import math

def find(pos):
    if pos < 8:
       return seed[pos - 1]
    n = math.isqrt(2 * (pos - 8))
    while n * (n + 1) // 2 < (pos - 8):
        n += 1
    x = 8 + ((n - 1) * n) // 2
    y = 2 * n - (pos - x)
    return find(y)


seed = "ntrhmspbn"
p = seed
start = 1383 + 100000000000000
length = 16


res = ''
for i in range(length):
    res += find(start + i)
print(res)