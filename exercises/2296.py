n = int(input())
menor_esforco = 1000000

for trilha_id in range(1, n+1):
    dados = list(map(int, input().split()))
    M, alturas = dados[0], dados[1:]

    esforco_volta = 0
    esforco_ida = 0
    for i in range(M-1):
        if alturas[i+1] > alturas[i]:
            esforco_ida += alturas[i+1] - alturas[i]

        if alturas[i] > alturas[i+1]:
            esforco_volta += alturas[i] - alturas[i+1]

    if esforco_ida < esforco_volta:
        esforco_trilha = esforco_ida
    else:
        esforco_trilha = esforco_volta

    if esforco_trilha < menor_esforco:
        menor_esforco = esforco_trilha
        melhor_trilha = trilha_id

print(melhor_trilha)