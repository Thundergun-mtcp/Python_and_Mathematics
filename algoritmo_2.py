for i in range(10):
    p = 1
    for j in range(i+1):
        p *= j+1
    print(f"O fatorial de {i+1} é {p}")