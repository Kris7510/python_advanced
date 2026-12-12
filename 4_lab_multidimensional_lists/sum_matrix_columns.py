rows, cols = map(int, input().split(", "))

matrix = []


for _ in range(rows):
    numbers = list(map(int, input().split()))
    matrix.append(numbers)

for col in range(cols):
    total_cols = 0
    for row in range(rows):
        total_cols += matrix[row][col]
    print(total_cols)


