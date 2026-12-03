lista = []
qnt_numeros = int(input("deseja informar quantos numeros?"))
for i in range(qnt_numeros):
    numeros = int(input("digite um numero"))
    lista.append(numeros)
cont = 0
impar = 0
par = 0
for numeros in lista:
    if numeros % 2 == 0:
        par += 1
    else:
        impar += 1
print("quantidade de numeros pares", par)
print("quantidade de numeros impares", impar)