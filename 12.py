# Lê a primeira fruta digitada pelo usuário
fruta1 = input("Digite a primeira fruta: ")

# Lê a segunda fruta digitada pelo usuário
fruta2 = input("Digite a segunda fruta: ")

# Lê a terceira fruta digitada pelo usuário
fruta3 = input("Digite a terceira fruta: ")

# Cria uma tupla com as três frutas informadas
frutas = (fruta1, fruta2, fruta3)

# Exibe a tupla criada
print("Tupla de frutas:", frutas)

# Lê a fruta que será pesquisada
busca = input("Digite uma fruta para procurar: ")

# Cria uma tupla com as duas mensagens possíveis
mensagens = ("A fruta não está na tupla.", "A fruta está na tupla.")

# Usa o resultado de busca in frutas como índice da tupla de mensagens
# Se for False, pega a posição 0
# Se for True, pega a posição 1
print(mensagens[busca in frutas])
