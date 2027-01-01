import sys
input = sys.stdin.readline

n, m = map(int, input().strip().split())
graph = [list(map(int, input().strip().split())) for _ in range(m)]

result = [[False] * n for _ in range(m)]
result[0][0] = True

for row in range(m):
    for col in range(n):
        if graph[row][col] == 1:
            if (row > 0 and result[row - 1][col]) or (col > 0 and result[row][col - 1]):
                result[row][col] = True

if result[m-1][n-1]:
    print('Yes')
else:
    print('No')