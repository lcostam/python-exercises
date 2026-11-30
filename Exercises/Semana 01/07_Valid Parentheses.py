''' 
Dada uma string com ()[]{}, retorne True se todos os símbolos fecham na ordem certa.

"()"       → True
"()[]{}"   → True
"(]"       → False
"([)]"     → False
"{[]}"     → True

'''
texto = "()"       
texto = "()[]{}"   
texto = "(]"      
texto = "([)]"    
texto = "{[]}"     

def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for c in s:
        if c in pairs:                          # é fechamento
            if not stack or stack[-1] != pairs[c]:
                return False                    # pilha vazia ou não combina
            stack.pop()
        else:                                   # é abertura
            stack.append(c)
    return not stack 

print(is_valid(texto))
    