naipes = {"H": 1, "C": 2, "D": 3, "S": 4}
faces = {"1": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7,
         "8": 8, "9": 9, "T": 10, "J": 11, "Q": 12, "K": 13}

N = int(input())

for _ in range(N):
    arr_cartas = input().split()

    c1 = (naipes[arr_cartas[1][1]] - 1) * 13 + faces[arr_cartas[1][0]]
    c2 = (naipes[arr_cartas[2][1]] - 1) * 13 + faces[arr_cartas[2][0]]
    c3 = (naipes[arr_cartas[3][1]] - 1) * 13 + faces[arr_cartas[3][0]]

    base_face = arr_cartas[0][0]
    base_naipe = arr_cartas[0][1]
    base_valor = faces[base_face]

    cartas = [c1, c2, c3]
    cartas_ordenadas = sorted(cartas)
    z1, z2, z3 = cartas_ordenadas


    if cartas == [z1, z2, z3]:
        distancia = 1
    elif cartas == [z1, z3, z2]:
        distancia = 2
    elif cartas == [z2, z1, z3]:
        distancia = 3
    elif cartas == [z2, z3, z1]:
        distancia = 4
    elif cartas == [z3, z1, z2]:   
        distancia = 5
    elif cartas == [z3, z2, z1]:
        distancia = 6

    nova_face_val = (base_valor + distancia) % 13
    if nova_face_val == 0:
        nova_face_val = 13
        
    for chave in faces:
        if faces[chave] == nova_face_val:
            nova_face = chave
            break

    carta_certa = nova_face + base_naipe
    print(carta_certa)