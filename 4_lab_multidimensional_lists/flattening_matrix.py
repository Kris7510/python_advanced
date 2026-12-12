rows = int(input())

matrix = []
final_elements = []

for _ in range(rows):

    row = list(map(int, input().split(", ")))
    matrix.append(row)

for elements in matrix:
    for element in elements:
        final_elements.append(element)

print(final_elements)





