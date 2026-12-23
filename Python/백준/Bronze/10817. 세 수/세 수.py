import sys
l = list(map(int, sys.stdin.readline().strip().split()))
l.sort()
print(l[1])