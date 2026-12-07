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


line = ''

for l in lines:
    l = l.strip()
    line += l

print(len(line) ** 2)
print(len(line))

for k in range(1, len(line) + 1):
    if check(k, line):
        print(k)
        break
