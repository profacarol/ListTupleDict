# Lê o primeiro número inteiro digitado pelo usuário
n1 = int(input("Digite o primeiro número: "))

# Lê o segundo número inteiro digitado pelo usuário
n2 = int(input("Digite o segundo número: "))

# Lê o terceiro número inteiro digitado pelo usuário
n3 = int(input("Digite o terceiro número: "))

# Lê o quarto número inteiro digitado pelo usuário
n4 = int(input("Digite o quarto número: "))

# Cria uma tupla com os quatro números informados
numeros = (n1, n2, n3, n4)

# Exibe a tupla criada
print("Tupla de números:", numeros)

# Lê o número que será pesquisado na tupla
procurado = int(input("Digite o número que deseja contar: "))

# Conta quantas vezes o número procurado aparece na tupla
quantidade = numeros.count(procurado)

# Exibe a quantidade de ocorrências encontradas
print("Quantidade de vezes que aparece:", quantidade)