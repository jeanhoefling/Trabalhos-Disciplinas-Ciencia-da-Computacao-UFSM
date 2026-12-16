t = int(input())
 
angulos = []
n = 3
while True:
    a = (n - 2) * 180 / n
    
    if(a > 179):
        break
    if (int(a) == a):
        angulos.append(int(a))
    n += 1
 
 
for _ in range (t):
    n = int(input())
    if n in angulos:
        print("YES")
    else:
        print("NO")
