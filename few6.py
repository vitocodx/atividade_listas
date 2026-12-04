c = int(input("!me diga a quantidades de turmas"))
cont = 0
for i in range (c):
  h = int(input("me diga a idades das pessoas"))
  cont = cont +5
  v = cont/c
if v <=25:
    print("sua turma é jovem")
elif v<= 60:
    print("sua turma é maior de idade")
else:
     print("sua turma é idosa")
