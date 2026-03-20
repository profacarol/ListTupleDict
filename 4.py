# Lê a primeira nota decimal digitada pelo usuário
nota1 = float(input("Digite a primeira nota: "))

# Lê a segunda nota decimal digitada pelo usuário
nota2 = float(input("Digite a segunda nota: "))

# Lê a terceira nota decimal digitada pelo usuário
nota3 = float(input("Digite a terceira nota: "))

# Cria uma lista com as três notas informadas
notas = [nota1, nota2, nota3]

# Mostra a lista de notas original
print("Notas originais:", notas)

# Calcula a média inicial somando as notas e dividindo pela quantidade de notas
media_inicial = sum(notas) / len(notas)

# Exibe a média inicial
print("Média inicial:", media_inicial)

# Encontra a menor nota da lista
menor_nota = min(notas)

# Descobre o índice da menor nota na lista
indice_menor = notas.index(menor_nota)

# Lê a nova nota que substituirá a menor nota
nova_nota = float(input("Digite a nova nota: "))

# Substitui a menor nota pela nova nota informada
notas[indice_menor] = nova_nota

# Mostra a lista após a substituição da menor nota
print("Notas após substituição:", notas)

# Ordena a lista de notas em ordem crescente
notas.sort()

# Exibe a lista já ordenada
print("Notas ordenadas:", notas)

# Calcula a nova média após a substituição e ordenação
nova_media = sum(notas) / len(notas)

# Exibe a nova média calculada
print("Nova média:", nova_media)