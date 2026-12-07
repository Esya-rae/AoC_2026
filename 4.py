def check(k, l):
    x = ['?'] * k
    for i in range(len(l)):
        if l[i] != '?':
            if x[i % k] == '?':
                x[i % k] = l[i]
            elif x[i % k] != l[i]:
                return False
    return True



f = open("input4.txt","r")
lines = f.readlines()

letters = [('r', 0), ('o', 1), ('y', 2), ('g', 3), ('b', 4), ('v', 5)]

res = 0

for l in lines:
    l = l.strip()

    for k in range(1, len(l) + 1):
        if check(k, l):
            print(k)
            res += k
            break

print(res)

