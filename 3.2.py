f = open("input3.txt","r")
lines = f.readlines()
grid = []
for line in lines:
    line = line.strip()
    grid.append([])
    for c in line:
        if c == '.':
            grid[-1].append(0)
        else:
            grid[-1].append(1)

res = 0
for k in range(0, len(grid)-1):
    for m in range(k, len(grid)):
        for i in range(0, len(grid[0])-1):
            for j in range(i+1, len(grid[0])):
                dx = j - i
                dy = m - k
                if m + dx > len(grid) - 1 or i - dy < 0:
                    continue
                if grid[k][i] == grid[m][j] == grid[k + dx][i - dy] == grid[m + dx][j-dy] == 1:
                    res += 1
                    print(k, i, '\t', m, j, '\t', k + dx, i - dy, '\t', m + dx, j - dy)

print(res)