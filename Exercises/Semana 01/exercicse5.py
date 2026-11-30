texto = "{}[]{{}}"
texto1 = "{}[]{{}]"


def valid_parentheses(exp):
    stand = {")":"(", "}":"{", "]":"["}
    output = []

    for e in exp:
        if e in stand:
            if not output or output[-1]!=stand[e]:
                return False
            output.pop()
        else:
            output.append(e)

    return not output

print(valid_parentheses(texto))
            