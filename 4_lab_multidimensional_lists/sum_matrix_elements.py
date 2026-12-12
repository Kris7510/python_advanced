rows, columns = list(map(int, input().split(", ")))

matrix = []
sums = 0

for _ in range(rows):
    row = list(map(int, input().split(", ")))

    matrix.append(row)

for row in matrix:
    sums += sum(row)
print(sums)

print(matrix)





# rows, columns = list(map(int, input().split(", ")))
#
# matrix = []
# sums = 0
#
# for _ in range(rows):
#     row = list(map(int, input().split(", ")))
#
#     matrix.append(row)
#
# for row in matrix:
#     sums += sum(row)
# print(sums)
#
#                                                               <----- proben kod, ne e kum zadachata
# cols = []
#
# for row in matrix:
#     for col in row:
#         cols.append(col)
#     cols.append("/")
#
# print((str(cols)).replace(", ", ""))