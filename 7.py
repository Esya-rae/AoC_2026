import sys
sys.setrecursionlimit(10**9)

def find(x):
    print(x)
    coord = coords[x]
    if coord[0] == 0:
        return coord[1]
    elif type(coord[0]) == int:
        a = find(coord[1][0])
        b = find(coord[1][1])
        if coord[0] == 1:
            coords[x] = (0, [(a[0] + b[0]) // 2, (a[1] + b[1]) // 2])
            return (a[0] + b[0]) // 2, (a[1] + b[1]) // 2
        else:
            coords[x] = (0, [2 * a[0] - b[0], 2 * a[1] - b[1]])
            return 2 * a[0] - b[0], 2 * a[1] - b[1]
    a = find(coord[0])
    coords[x] = (0, [(a[0] + coord[1][0]), (a[1] + coord[1][1])])
    return (a[0] + coord[1][0]), (a[1] + coord[1][1])





f = open("input.txt", "r")
lines = f.readlines()

coords = dict()
for line in lines:
    line = line.strip().split()
    if len(line) == 4:
        coords[line[0]] = (0, list(map(int, line[-1].split(','))))
    elif len(line) == 6:
        if line[0] not in coords:
            coords[line[0]] = (1, (line[-3], line[-1]))
        if line[-3] not in coords:
            coords[line[-3]] = (2, (line[0], line[-1]))
        if line[-1] not in coords:
            coords[line[-1]] = (3, (line[0], line[-3]))
    elif len(line) == 5:
        coords[line[0]] = (line[-1], list(map(int, line[2].split(','))))
        if line[-1] not in coords or (type(coords[line[-1]][0]) != str and coords[line[-1]][0] != 0):
            coords[line[-1]] = (line[0], [-coords[line[0]][1][0], -coords[line[0]][1][1]])


print(coords["JVC"])
print(coords["HVQP"])
print(coords['GHRCRD'])
# print(coords)
# print(find("JVC"))
#
# print(coords)
print(find('TC'))

#TC is -341,+280 from GHRCRD
#TC is between QVM and KJTW
