print("escolha o seu cargo")
print("1.programador de sistemas")
print("2. analista de sistemas")
print("3. analista de banco de dados")
cargo = int(input("qual seu cargo"))
salario = float(input("qual seu salario"))
if cargo == 1:
   salario = salario *1.3
   print(salario)
elif cargo == 2:
    salario = salario *1.2
    print(salario)
elif cargo == 3:
  salario = salario *1.15
  print(salario)
else:
    print("cargo invalido") 


