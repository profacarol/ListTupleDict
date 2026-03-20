# Lê o primeiro número inteiro digitado pelo usuário
n1 = int(input("Digite o primeiro número: "))

# Lê o segundo número inteiro digitado pelo usuário
n2 = int(input("Digite o segundo número: "))

# Lê o terceiro número inteiro digitado pelo usuário
n3 = int(input("Digite o terceiro número: "))

# Lê o quarto número inteiro digitado pelo usuário
n4 = int(input("Digite o quarto número: "))

# Cria a lista com os quatro números lidos
lista = [n1, n2, n3, n4]

# Exibe a lista criada
print("Lista criada:", lista)

# Mostra o tamanho da lista antes da tentativa de remoção
print("Tamanho antes:", len(lista))

# Lê o valor que o usuário deseja remover
alvo = int(input("Digite o valor que deseja remover: "))

# Usa o operador in para verificar se o valor existe
# Se existir, o remove() é executado por causa do curto-circuito do and
alvo in lista and lista.remove(alvo)

# Exibe a lista depois da tentativa de remoção
print("Lista depois:", lista)

# Mostra o tamanho da lista depois da tentativa de remoção
print("Tamanho depois:", len(lista))