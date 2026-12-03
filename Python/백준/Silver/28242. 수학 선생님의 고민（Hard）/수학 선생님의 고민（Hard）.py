import sys
from math import isqrt, gcd
input = sys.stdin.readline

n = int(input())
D = 5*n*n+10*n+1
s = isqrt(D)
if s*s == D:
    p = s - (n + 1)
    q = 2 * n
    g = gcd(p, q)

    a = q // g
    b = -(p // g)
    c = n // a
    d = (n + 2) // (-b)

    print(a, b, c, d)
else:
    print(-1)