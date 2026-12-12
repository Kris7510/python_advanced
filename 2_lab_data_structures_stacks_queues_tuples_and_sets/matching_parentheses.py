equation = input()

stack = []

final_equation = []

for i in range(len(equation)):

    if equation[i] == "(":
        stack.append(i)
    elif equation[i] ==")":
        start_index = stack.pop()
        end_index =  i + 1

        if i not in final_equation:
            i = (equation[start_index:end_index])
            final_equation.append(i)

print("\n".join(final_equation))



