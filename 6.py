
print("CAUCULO DE GRANDEZAS ELETRICAS")
print(30*"*")
print("1.tensão(em volt)")
print(".2 resistencia( em ohm)")
print("3. corrente (em ampere)")
opção = int(input("qual grandeza deseja caucular?"))

if opção == 1:

  r =float(input("digite o valor de r:"))
  u = r * i   
  i = float(input("digite o valor de i"))

  print(u)

elif opção == 2: 
  u = float(input("digite o valor de u"))
  r = float(input("digite o valor de r"))
  i = u/r
  ptint(i)

elif opção == 3:
  i = float(input("digite o valor de i"))
  u = float(input("digite o valor de u"))
  r = i/u
  print(r)
else: 
  print ("opções erradas")


 