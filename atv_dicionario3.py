pessoas = {}
menores = {}

while True:
    cpf = input("Digite o CPF (ou 0 para encerrar): ")

    if cpf == "0":
        break

    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))

    pessoas[cpf] = [nome, idade]

for cpf, dados in list(pessoas.items()):
    if dados[1] < 18:
        menores[cpf] = dados
        del pessoas[cpf]

print("Pessoas maiores de 18 anos:")
print(pessoas)

print("Pessoas menores de 18 anos:")
print(menores)