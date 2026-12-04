ano_nasc = int(input("insira sua data de nascimento"))
ano_atual = 2026

idade = ano_atual - ano_nasc
if (idade>=16 ):
    print("apto para votar")
else:
   print ("inapto para votar")