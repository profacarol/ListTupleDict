# Lê o nome do produto digitado pelo usuário
nome = input("Digite o nome do produto: ")

# Lê o preço do produto e converte o valor para decimal
preco = float(input("Digite o preço do produto: "))

# Lê a quantidade do produto e converte o valor para inteiro
quantidade = int(input("Digite a quantidade do produto: "))

# Cria o dicionário com os dados iniciais do produto
produto = {"nome": nome, "preco": preco, "quantidade": quantidade}

# Exibe o dicionário original
print("Produto original:", produto)

# Lê o percentual de aumento que será aplicado ao preço
percentual = float(input("Digite o percentual de aumento: "))

# Atualiza o preço aplicando o aumento percentual informado
produto["preco"] = produto["preco"] + (produto["preco"] * percentual / 100)

# Atualiza a quantidade somando 2 unidades
produto["quantidade"] = produto["quantidade"] + 2

# Calcula o total multiplicando o preço atualizado pela quantidade atualizada
total = produto["preco"] * produto["quantidade"]

# Exibe o dicionário após as atualizações
print("Produto atualizado:", produto)

# Exibe o valor total calculado
print("Total em estoque:", total)