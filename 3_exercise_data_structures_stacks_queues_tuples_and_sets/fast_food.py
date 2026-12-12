from collections import deque

food = int(input())
orders = deque(map(int, input().split()))

print(max(orders))

while orders:
    current_order = orders[0]

    if food < current_order:
        print(f"Orders left: {' '.join(map(str, orders))}")
        break

    food -= orders.popleft()

if not orders:
    print("Orders complete")