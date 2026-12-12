lines = int(input())

stack = []

for _ in range(lines):

    query = input().split()
    cmd = query[0]

    if cmd == '1':
        number = int(query[1])
        stack.append(number)
    elif cmd == '2':
        if stack:
            stack.pop()
    elif cmd == '3':
        if stack:
            print(max(stack))
    elif cmd == '4':
        if stack:
            print(min(stack))

print(*(list(reversed(stack))), sep=", ")
