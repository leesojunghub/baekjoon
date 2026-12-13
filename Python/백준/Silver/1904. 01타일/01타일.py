import sys
input = sys.stdin.readline

n = int(input())
a, b = 1, 2
for _ in range(1, n):
    a, b = b, (a + b) % 15746
print(a)