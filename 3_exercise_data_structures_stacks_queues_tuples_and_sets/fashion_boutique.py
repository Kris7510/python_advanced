clothes = list(map(int, input().split()))
capacity_of_a_rack = int(input())

ranks = 1
used_capacity = 0

while clothes:
    current_cloth = clothes.pop()

    if used_capacity + current_cloth <= capacity_of_a_rack:
        used_capacity += current_cloth
    else:
        ranks += 1
        used_capacity = current_cloth

print(ranks)