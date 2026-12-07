f = open("input2.txt","r")
line = f.readline().strip()
letters = [('r', 0), ('o', 1), ('y', 2), ('g', 3), ('b', 4), ('v', 5)]

d = dict()
for l in letters:
    d[l[0]] = l[1]
s = 0
counter = dict()
for l in line:
    if l not in counter:
        counter[l] = 1
    else:
        counter[l] += 1
    s += 1
print(counter)
pos = 0
while s != 0:
    max_m = pos
    max_l = ''
    for l in letters:
        if l[0] in counter and counter[l[0]] > 0:
            a = pos // 6 * 6 + d[l[0]]
            if a <= pos:
                a += 6
            if max_m < a:
                max_m = a
                max_l = l[0]

    a = pos // 6 * 6 + d[max_l]
    if a <= pos:
        a += 6
    pos = a
    pos += (counter[max_l] - 1) * 6
    s -= counter[max_l]
    counter[max_l] = 0


print(pos)