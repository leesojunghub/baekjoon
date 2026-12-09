import sys
input = sys.stdin.readline

n = int(input())
s = {
    "STRAWBERRY": 0,
    "BANANA": 0,
    "LIME": 0,
    "PLUM": 0,
}
for _ in range(n):
    key, count = input().split()
    s[key] += int(count)

if 5 in s.values():
    print("YES")
else:
    print("NO")