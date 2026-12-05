import sys
input = sys.stdin.readline

n = int(input())
now = set()
for _ in range(n):
    name, action = input().split()
    if action == "enter":
        now.add(name)
    else:
        now.remove(name)
for i in sorted(now, reverse=True):
    print(i)