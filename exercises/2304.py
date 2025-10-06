I, N = map(int, input().split())

jogadores = {'D': I, 'E': I, 'F': I}

for i in range(N):
    dados = list(input().split())

    if dados[0] == 'C':
        jogadores[dados[1]] -= int(dados[2])
    elif dados[0] == 'V':
        jogadores[dados[1]] += int(dados[2])
    elif dados[0] == 'A':
        jogadores[dados[1]] += int(dados[3])
        jogadores[dados[2]] -= int(dados[3])

print(jogadores['D'], jogadores['E'], jogadores['F'])