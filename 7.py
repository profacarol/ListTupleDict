# Lê o nome do aluno digitado pelo usuário
nome = input("Digite o nome do aluno: ")

# Lê a idade do aluno e converte o valor para inteiro
idade = int(input("Digite a idade do aluno: "))

# Cria o dicionário inicial com nome e idade
aluno = {"nome": nome, "idade": idade}

# Exibe o dicionário antes de adicionar a nota
print("Antes de adicionar a nota:", aluno)

# Lê a nota do aluno e converte o valor para decimal
nota = float(input("Digite a nota do aluno: "))

# Adiciona a chave "nota" ao dicionário com o valor informado
aluno["nota"] = nota

# Exibe o dicionário após adicionar a nova chave
print("Depois de adicionar a nota:", aluno)