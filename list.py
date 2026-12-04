frutas = []
frutas.append("banana")
frutas.append("maça")
frutas.append("cacau")
frutas.append("abacate")
frutas.append("morango")
print(frutas)

# questão 2

numeros = [10,20,30,40,50]
print(numeros)
numeros.sort(reverse = True)

# questão 3

alunos = ["vitor", "pedro", "gabriel"]
alunos.append("lucas")
alunos.append("tales")
print(numeros) 

# questão 4

linguagens = ["python", "java", "c++", "php"]
linguagens.insert (2, "javascript")
print(linguagens)

# questão 5

numero= [1,2,3,4,5,6]
print(numero)
numero.pop(5)
print(numero)

# questão 6 

cores = ["azul", "verde", "vermelho", "verde", "amarelo"]
cores.remove("verde")

# questão 7

lista = ["aguia", "gato", "peixe", "leão", "onça"]
del lista [3]

# questão 8 

import random

sorteiro = []

while True: 
    i = input("deseja adicionar um nome? s para sim e n para não")
    if i == "s":
        sorteiro.append(input("qual nome quer?"))
    else: 
        break
sorteiro.sort
print(sorteiro)


random.choise(sorteiro) 
print(sorteiro)

         
