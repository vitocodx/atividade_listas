qnt_notas = int(input("digite a quantidade de notas:"))
soma = 0
aprovados = 0
maior_nota = 0
menor_nota = 0
for i in range (qnt_notas):
    nota_aluno = float(input("insira a nota do aluno:"))
    soma += nota_aluno
    
    if nota_aluno >= 6:
        aprovados += 1

    if i == 0:
        maior_nota = nota_aluno
        menor_nota = nota_aluno

    if nota_aluno > maior_nota:
        maior_nota = nota_aluno

    if nota_aluno < menor_nota:
        menor_nota = nota_aluno

print(f"A média de notas da turma é: {soma/qnt_notas}")
print(f"A maior nota é: {maior_nota}")
print(f"A menor nota é: {menor_nota}")
print(f"A quantidade de alunos aprovados é: {aprovados}")