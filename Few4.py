par = 0
impar = 0
for i in range (1,10):
    numero = int(input("digite o numero"))
    if numero %2 == 0:
       par += 1
    else:
         impar += 1
print("as quantidades de pares são", par)
print("as quantidades de impares são", impar)