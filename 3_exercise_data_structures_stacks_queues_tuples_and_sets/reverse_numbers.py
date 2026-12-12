numbers = list(map(int, input().split()))

stack = []

for i in range(len(numbers)):
    number = numbers.pop()

    stack.append(number)

print(stack)
print(*stack)
