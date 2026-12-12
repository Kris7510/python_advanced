parentheses = input()

stack = []

for char in parentheses:
    if char in "([{":
        stack.append(char)
    elif char in ")]}":
        if not stack:
            print("NO")
            break
        top = stack.pop()
        if (top == "(" and char != ")") or (top == "[" and char != "]") or (top == "{" and char != "}"):
            print("NO")
            break
else:
    if not stack:
        print("YES")

    else:
        print("NO")
