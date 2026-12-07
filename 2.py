f = open("input2.txt","r")
line = f.readline().strip()
letters = [('r', 0), ('o', 1), ('y', 2), ('g', 3), ('b', 4), ('v', 5)]

d = dict()
for l in letters:
    d[l[0]] = l[1]
pos = 0
for letter in line:
    a = pos//6*6 + d[letter]
    if a <= pos:
        a += 6
    pos = a
print(pos)