# Exercício 5 - Classificação por idade
n = int(input("Quantas pessoas? "))
soma = 0
for i in range(n):
    idade = int(input("Idade: "))
    soma += idade
media = soma / n
if media <= 25:
    print("Turma jovem")
elif media <= 60:
    print("Turma adulta")
else:
    print("Turma idosa")