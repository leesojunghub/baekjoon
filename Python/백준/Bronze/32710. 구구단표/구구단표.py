import sys

n = int(sys.stdin.readline())

if 1 <= n <= 9:
    print(1)
    sys.exit()

for i in range(2, 10):
    if n % i == 0 and 1 <= n // i <= 9:
        print(1)
        sys.exit()

print(0)