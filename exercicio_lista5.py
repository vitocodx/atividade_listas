import random 
nomes =  [] 
quantidade = int(input("quantas pessoas compraram a rifa: "))
for i in range(quantidade): 
        nome = input("digite o nome da pessoa: ")
        nomes.append(nome)
ganhador = random.choice(nomes)
print(f"o ganhador do sorteiro de rifa foi: {ganhador}")