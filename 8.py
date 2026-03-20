# Lê o nome do produto digitado pelo usuário
nome = input("Digite o nome do produto: ")

# Lê o preço do produto e converte o valor para decimal
preco = float(input("Digite o preço do produto: "))

# Cria o dicionário com nome e preço
produto = {"nome": nome, "preco": preco}

# Exibe o dicionário antes da tentativa de remoção
print("Antes da remoção:", produto)

# Tenta remover a chave "desconto" sem gerar erro caso ela não exista
produto.pop("desconto", "Chave não encontrada")

# Exibe o dicionário depois da tentativa de remoção
print("Depois da remoção:", produto)
