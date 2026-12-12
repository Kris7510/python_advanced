rows = int(input())

matrix = []
finals_evens = []

for _ in range(rows):

    row = list(map(int, input().split(", ")))
    matrix.append(row)

for row in matrix:
    even = []

    for elem in row:
        if elem % 2 == 0:
            even.append(elem)
    finals_evens.append(even)

print(finals_evens)