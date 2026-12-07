def press(x, button):
    if len(button) == 3:
        return int(str(x) + button[1])
    if len(button) == 4:
        if button[1] == '/':
            return x // int(button[2])
        return x * int(button[2])
    if button == '[oct]':
        return int(str(oct(x))[2:])
    if button == '[bksp]':
        return x // 10
    x = str(x)
    y = ''
    for c in x:
        if c == button[1]:
            y += button[-2]
        else:
            y += c
    return int(y)

f = open("input5.txt","r")
lines = f.readlines()
buttons = lines[0].strip().split()
print(buttons)

s = [0] * 100000
s[0] = 1
res = 0

for k in range(10):
    for i in range(len(s)):
        if s[i] == 1:
            for button in buttons:
                v = press(i, button)
                if v < 10000:
                    s[v] = 1

    for i in range(len(s)):
        if s[i] == 1:
            for button in buttons:
                v = press(i, button)
                if v < 10000:
                    s[v] = 1
    for i in range(len(s)):
        if s[i] == 1:
            for button in buttons:
                v = press(i, button)
                if v < 10000:
                    s[v] = 1

for i in range(10000):
    if s[i] == 1:
        res += i

print(res)

