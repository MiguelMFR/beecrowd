cnt = 1

while True:
    N, M = map(int, input().split())
    
    if N == M == 0:
        break
    
    temperaturas = [int(input()) for _ in range(N)]       
    somaTemperatura = [0]
    
    for t in temperaturas:
        somaTemperatura.append(somaTemperatura[-1] + t)
    
    media_atual = int((somaTemperatura[M] - somaTemperatura[0])/M)
    maior_media = media_atual
    menor_media = media_atual
    
    for i in range(1, N - M + 1):           
        
        soma_atual = somaTemperatura[i+M] - somaTemperatura[i]       
        media_atual = int(soma_atual/M)
        
        if media_atual < menor_media:
            menor_media = media_atual
        if media_atual > maior_media:
            maior_media = media_atual
    
    print(f"Teste {cnt}")  
    print(menor_media, maior_media)
    print()
    cnt += 1