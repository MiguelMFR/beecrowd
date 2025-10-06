n = int(input())
cnt = 1

while n != 0:
    jog1 = input()
    jog2 = input()

    print(f"Teste {cnt}")
    for _ in range(n):
        A, B = map(int, input().split())
        soma = A + B
        if soma % 2 == 0:
            print(jog1)
        else:
            print(jog2)

    print()
    cnt += 1
    n = int(input())