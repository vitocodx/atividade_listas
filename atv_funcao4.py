def lista(numeros):
    pares = []

    for numero in numeros:
        if numero % 2 == 0:
            pares.append(numero)
    return pares
numeros = []
for i in range(10):
    numero = int(input("Digite um número: "))
    numeros.append(numero)

print("A lista de números pares é:", lista(numeros))
