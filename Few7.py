qnt_turmas = int(input("digite a quantidade de turmas"))
qnt_alunos = 0
for i in range(qnt_turmas):
    while True:
        alunos = int(input("digite a quantidade de alunos"))
        if alunos >0 and alunos <=40:
            qnt_alunos += alunos 
            break
        else:
             print("o numero ultrapassa o limite \n um numero maior que 0 de 1 a 40")
print("a quantidade de alunos e:", qnt_alunos/qnt_turmas)
   
    
    
     


    



