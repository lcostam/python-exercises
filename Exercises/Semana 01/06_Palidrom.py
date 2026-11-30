''' 
Retorne True se a frase for palíndromo, considerando só letras e números e ignorando maiúsculas e minúsculas.

"A man, a plan, a canal: Panama"  → True
"race a car"                       → False

'''

texto = "A man, a plan, a canal: Panama"
texto2 = "race a car" 

def clear_text(text):
    return "".join([t.lower() for t in text if t.isalnum()])  

def is_palindrome(text):
   palidrome = clear_text(text)
   return palidrome == palidrome[::-1]
    
def is_palindrome2(text):
    text_limpo = clear_text(text)
    i = 0
    j = len(text_limpo)-1

    while (i < j):
        if not text_limpo[i] == text_limpo[j]:
            return False
        i+=1
        j-=1

    return True


print(is_palindrome(texto))
print(is_palindrome(texto2))
print(is_palindrome2(texto))
print(is_palindrome2(texto2))

