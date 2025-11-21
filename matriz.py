def matriz(a,b,c):
    for i in range(3):
        c[i] = a[i] - b[i]

a = [8.0, 4.0, 12.0]
b = [5.0, 2.0, 9.0]
c = [0.0, 0.0, 0.0]

matriz (a,b,c)

print("resultado", c)