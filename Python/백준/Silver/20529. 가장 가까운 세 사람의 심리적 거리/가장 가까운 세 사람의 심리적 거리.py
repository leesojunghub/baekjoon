import sys
from itertools import combinations

input = sys.stdin.readline


def distance(a, b, c):
    score = 0
    for i in range(4):
        if not (a[i] == b[i] == c[i]):
            score += 2
    return score


t = int(input())

for _ in range(t):
    n = int(input())
    people = input().split()

    if n >= 33:
        print(0)
        continue

    answer = 8  # 네 자리에서 각각 최대 2점
    for a, b, c in combinations(people, 3):
        answer = min(answer, distance(a, b, c))

    print(answer)