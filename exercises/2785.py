N = int(input())
m = [list(map(int, input().split())) for _ in range(N)]
dp = [[0] * N for _ in range(N)]

for i in range(N):
    for j in range(N):
        base = 0
        for k in range(j, j - (i + 1), -1):
            if k >= 0:
                base += m[i][k]
        dp[i][j] = base
        if i > 0 and j > 0:
            dp[i][j] += min(dp[i-1][j], dp[i-1][j-1])
        elif i > 0:
            dp[i][j] += dp[i-1][j]

print(dp[N-1][N-1])