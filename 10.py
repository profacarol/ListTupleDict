# Cria a agenda inicial com dois contatos já cadastrados
agenda = {"Ana": "1111-1111", "Bruno": "2222-2222"}

# Exibe a agenda no estado inicial
print("Agenda inicial:", agenda)

# Lê o nome do novo contato que será adicionado
novo_nome = input("Digite o nome do novo contato: ")

# Lê o telefone do novo contato
novo_telefone = input("Digite o telefone do novo contato: ")

# Adiciona o novo contato na agenda usando acesso por chave
agenda[novo_nome] = novo_telefone

# Exibe a agenda após a adição
print("Após adicionar contato:", agenda)

# Lê o nome do contato que o usuário deseja atualizar
nome_atualizar = input("Digite o nome do contato que deseja atualizar: ")

# Lê o novo telefone que poderá substituir o antigo
telefone_novo = input("Digite o novo telefone: ")

# Atualiza o telefone somente se o nome existir na agenda
# O método __setitem__ faz a atribuição da chave sem usar if
nome_atualizar in agenda and agenda.__setitem__(nome_atualizar, telefone_novo)

# Exibe a agenda após a tentativa de atualização
print("Após atualizar contato:", agenda)

# Lê o nome do contato que poderá ser removido
nome_remover = input("Digite o nome do contato que deseja remover: ")

# Remove o contato sem gerar erro caso ele não exista
agenda.pop(nome_remover, None)

# Exibe a agenda após a tentativa de remoção
print("Após remover contato:", agenda)

# Cria uma lista com os nomes da agenda em ordem alfabética
nomes_ordenados = sorted(agenda.keys())

# Exibe os nomes ordenados
print("Nomes ordenados:", nomes_ordenados)
