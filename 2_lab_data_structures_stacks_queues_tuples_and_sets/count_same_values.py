numbers = tuple([float(num) for num in input().split()])


data = {}

for number in numbers:
    if number not in data:
        data[number] = 1
    else:
        data[number] += 1

for key, value in data.items():

    print(f"{key} - {value} times")




