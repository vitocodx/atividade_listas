cont = 0
resposta = input("Telefonou para a vítima?")
if resposta == "sim":
  cont += 1
resposta = input("Esteve no local do crime?")
if resposta == "sim":
    cont += 1
resposta = input("Mora perto da vítima?")
if resposta == "sim":
    cont += 1
resposta = input("Devia para a vítima?")
if resposta == "sim":
    cont += 1
resposta = input("Já trabalhou com a vítima?")
if resposta == "sim":
    cont += 1

if cont == 5:
    print("assasino")
elif cont == 3 or 4:
  print("cumplice")
elif cont == 2:
    print("suspeito")
else:
    print("inocente")

