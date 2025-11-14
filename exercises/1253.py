N = int(input())
alfabeto = [chr(ord("A")+i) for i in range(26)]

for _ in range(N):
    texto_codificado = input()
    deslocamento = int(input())
    
    texto_decodificado = ""
    for palavra in texto_codificado:
        if palavra in alfabeto:
            posicao = alfabeto.index(palavra) % len(alfabeto)
            texto_decodificado += alfabeto[posicao-deslocamento]
        
    print(texto_decodificado)
    