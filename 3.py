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
    for i in range(0, len(grid[0])-1):
        for j in range(i+1, len(grid[0])):
            d = j - i
            if k + d > len(grid)-1:
                continue
            if grid[k][i] == grid[k][j] == grid[k + d][i] == grid[k + d][j] == 1:
                res += 1

print(res)