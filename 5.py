def press(x, button):
    print(x, button)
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

s = set()
for button in buttons:
    v = press(0, button)
    s.add(v)
    for button2 in buttons:
        v1 = press(v, button2)
        s.add(v1)
        for button3 in buttons:
            v2 = press(v1, button3)
            s.add(v2)


print(s)
print(sum(s))
