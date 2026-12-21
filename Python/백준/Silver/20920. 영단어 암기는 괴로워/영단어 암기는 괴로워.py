import sys
from collections import Counter
input = sys.stdin.readline

n, m = map(int, input().split())
l = [input().strip() for _ in range(n)]
c = Counter(l)
for word, count in sorted(c.items(), key=lambda x: (-x[1], -len(x[0]), x[0])):
    if len(word) >= m:
        print(word)