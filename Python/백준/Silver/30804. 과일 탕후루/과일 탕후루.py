import sys
input = sys.stdin.readline

n = int(input())
s = list(map(int, input().split()))

counts = [0] * 10
kinds = set()
left = 0
right = 0
answer = 0

while right < n:
    fruit = s[right]
    counts[fruit] += 1
    kinds.add(fruit)

    while len(kinds) > 2:
        fruit = s[left]
        counts[fruit] -= 1
        if counts[fruit] == 0:
            kinds.remove(fruit)
        left += 1

    answer = max(answer, right - left + 1)
    right += 1

print(answer)