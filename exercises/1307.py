N = int(input())

for i in range(1, N+1):
    s1 = int(input(), 2)
    s2 = int(input(), 2)

    while s1 != s2:
        if s1 > s2:
            s1 = s1 - s2
        else:
            s2 = s2 - s1

    if s1 == 1:
        print(f"Pair #{i}: Love is not all you need!")
    else:
        print(f"Pair #{i}: All you need is love!")