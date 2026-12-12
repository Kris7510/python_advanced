name = input()

stack = []

while name != "End":

    if name == "Paid":
        remaining_people = len(stack)

        print("\n".join(stack))
        print(f"{remaining_people} people remaining.")
        break

    elif name not in stack:
        stack.append(name)

    name = input()