texto = "{[()]}"
texto2 = "{[(])}"


def valid_parenthese(texto):
    stand = {')': '(',']': '[','}': '{'}
    output = []

    for t in texto:
        if t in stand:
            if not output or output[-1]!=stand[t]:
                return False
            output.pop()
        else:
            output.append(t)

    return not output


print(valid_parenthese(texto))

print(valid_parenthese(texto2))