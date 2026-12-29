import sys
input = sys.stdin.readline

left = list(input().strip())
right = []
m = int(input())
for _ in range(m):
    command = input().strip()
    if command == 'L':
        if left:
            right.append(left.pop())
    elif command == 'D':
        if right:
            left.append(right.pop())
    elif command == 'B':
        if left:
            left.pop()
    elif command[0] == 'P':
        left.append(command[-1])
print(''.join(left)+''.join(reversed(right)))