import sys
input = sys.stdin.readline

n = int(input())
dp = [0] * (n + 1)
for i in range(1, n + 1):
    dp[i] = min(dp[i-j] + 1 for j in (1,2,5,7) if i >= j)
print(dp[n])