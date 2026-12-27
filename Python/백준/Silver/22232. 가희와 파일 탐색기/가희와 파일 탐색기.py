import sys
input = sys.stdin.readline

n, m = map(int, input().split())
data = []
for _ in range(n):
    a, b = map(str, input().strip().split('.'))
    data.append((a,b))
ext = {input().strip() for _ in range(m)}
data.sort(key=lambda x: (x[0], x[1] not in ext, x[1]))
for i in data:
    print(i[0]+'.'+i[1])