''' 


'''

texto = "()"       
texto = "()[]{}"   
texto = "(]"      
texto = "([)]"    
texto = "{[]}"     


def is_valid(text):
    exp = {")": "(", "]":"[", "}":"{"}
    stack = []
    for t in text:
        if t in exp:
            if not stack or stack[-1] != exp[t]:
                return False
            stack.pop()
        else:
            stack.append(t)
    return not stack

