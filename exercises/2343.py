n = int(input())
coordenadas_raios = set()
raio_repetido = 0

for _ in range(n):
    coordenada = input()
    if coordenada in coordenadas_raios:
        raio_repetido = 1
    coordenadas_raios.add(coordenada)

print(raio_repetido)