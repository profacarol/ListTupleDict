fila = ["Ana", "Bruno"] #variável fila recebe uma lista
print("Fila inicial:", fila) #exibe a lista

nome1 = input("Digite o 1º nome: ") #variável nome1 recebe o primeiro nome digitado pelo usuário
nome2 = input("Digite o 2º nome: ") #variável nome1 recebe o primeiro nome digitado pelo usuário
fila.extend([nome1, nome2]) #o comando extend adiciona uma fila ao final de outra fila, é como se a fila fosse 'estendida' adicionando outra fila
print("Após adicionar dois nomes:", fila) #exibe a lista atualizada após o extend()

prioritario = input("Digite o nome do cliente prioritário: ") #prioritario recebe o nome do cliente com prioridade
fila.insert(1, prioritario) #insert() adiciona o nome da variável prioritario na posição 1
print("Após inserir o cliente prioritário na posição 1:", fila) #Exibe a lista após inserir o usuário na posição 1

atendido = fila.pop(0) #remove o cliente da posição 0 pois ele foi atendido
print("Cliente atendido:", atendido) #Exibe o nome do cliente atendido
print("Fila final:", fila) #Exibe a lista fila após o cliente da posição 0 ter sido atendido