# Lê a primeira nota decimal digitada pelo usuário
nota1 = float(input("Digite a primeira nota: "))

# Lê a segunda nota decimal digitada pelo usuário
nota2 = float(input("Digite a segunda nota: "))

# Lê a terceira nota decimal digitada pelo usuário
nota3 = float(input("Digite a terceira nota: "))

# Cria uma tupla com as três notas informadas
notas = (nota1, nota2, nota3)

# Exibe a tupla de notas criada
print("Tupla de notas:", notas)

# Calcula a média das notas sem alterar a tupla
media = sum(notas) / len(notas)

# Exibe a média calculada
print("Média das notas:", media)