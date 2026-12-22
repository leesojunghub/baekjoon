import sys
input = sys.stdin.readline

n = int(input())
i = 0
now = n
while True:
    now = (now // 10 + now % 10) % 10 + (now % 10) * 10
    i += 1
    if  now == n:
        break

print(i)