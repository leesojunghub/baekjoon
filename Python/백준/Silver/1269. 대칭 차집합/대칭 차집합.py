import sys
input = sys.stdin.readline

i = input().strip()
a = set(map(int, input().split()))
b = set(map(int, input().split()))
print(len(a^b))