''' 
Você trabalha em um sistema que recebe duas listas de usuários cadastrados em plataformas diferentes.

Precisa identificar quais usuários estão presentes nas duas plataformas.

'''

platform_a = [101, 102, 103, 104, 105, 106]
platform_b = [103, 104, 105, 107, 108]

users = list(set(platform_a) & set(platform_b))

users.sort()

print(users)

''' 
Pergunta adicional: qual seria a vantagem de utilizar set em vez de dois loops aninhados?

A eficiência do código, enquanto usando set() temos em média O(1), com Loop aninhado teriam eficiência O(n2)


'''