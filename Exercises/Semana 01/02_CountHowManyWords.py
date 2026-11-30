''' Você recebe uma lista de palavras e precisa contar quantas vezes cada palavra aparece.

'''

words = [
    "python", "java", "python",
    "php", "java", "python", "ruby"
]

l = {}

for index, word in enumerate(words):
    l[word] = l.get(word,0)+1

print(l)