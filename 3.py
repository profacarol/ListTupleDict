# Lê o primeiro número inteiro digitado pelo usuário
n1 = int(input("Digite o primeiro número: "))

# Lê o segundo número inteiro digitado pelo usuário
n2 = int(input("Digite o segundo número: "))

# Lê o terceiro número inteiro digitado pelo usuário
n3 = int(input("Digite o terceiro número: "))

# Cria uma lista com os três números informados
lista = [n1, n2, n3]

# Mostra a lista original
print("Lista original:", lista)

# Atualiza o último elemento da lista com a soma dos dois primeiros
lista[2] = lista[0] + lista[1]

# Exibe a lista após a atualização do último elemento
print("Lista atualizada:", lista)