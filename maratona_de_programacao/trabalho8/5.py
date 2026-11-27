t = int(input())

for _ in range (t):
    n = int(input())
    u = r = 0

    s = input()
    passou = False
    for i in range (n):
        if s[i] == 'U':
            u += 1
        elif s[i] == 'R':
            r += 1
        elif s[i] == 'D':
            u -= 1
        else:
            r -= 1

        if u == 1 and r == 1:
            passou = True

    if passou:
        print("YES")
    else:
        print("NO")