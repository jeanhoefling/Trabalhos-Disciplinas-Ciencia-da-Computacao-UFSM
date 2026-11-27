def distancia_ponto_segmento(px, py, ax, ay, bx, by):
    dx = bx - ax
    dy = by - ay

    t = ((px - ax)*dx + (py - ay)*dy) / (dx**2 + dy**2)
    t = max(0, min(1, t))

    x = ax + t*dx
    y = ay + t*dy

    return ((px-x)**2 + (py-y)**2)**0.5

while True:
    try:
        n_aletas = int(input())

        l, h = map(int, input().split())

        aletas = []
        for i in range (n_aletas):
            yi, xf, yf = map(int, input().split())
            if i % 2 == 0:
                aletas.append((0, yi, xf, yf))
            else:
                aletas.append((l, yi, xf, yf))

        minimo = l
        for i, aleta in enumerate(aletas):
            k = abs(l - abs(aleta[0] - aleta[2]))
            if k < minimo:
                minimo = k
            if (i < n_aletas - 1):
                prox = aletas[i+1]

                dist = distancia_ponto_segmento(aleta[2], aleta[3], 
                                                prox[0], prox[1], prox[2], prox[3])
                if dist < minimo:
                    minimo = dist

        print(f"{minimo:.2f}")
    except:
        break
