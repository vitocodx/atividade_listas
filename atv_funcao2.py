def maior_numero(num):
    numero_maior = numeros[0]
    for numero in numeros:
        if numero > numero_maior:
            numero_maior = numero
    return numero_maior

qnt_numeros = int(input("Digite a quantidade de números: "))
numeros = []
for i in range(qnt_numeros):
        numero = int(input("Digite um número: "))
        numeros.append(numero)

print("O maior número digitado é:", maior_numero(numeros))
