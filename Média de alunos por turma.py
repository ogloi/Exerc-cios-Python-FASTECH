# Exercício 7 - Média de alunos por turma
qtd = int(input("Quantas turmas? "))
total = 0
for i in range(qtd):
    alunos = int(input("Alunos na turma (máx 40): "))
    while alunos > 40:
        alunos = int(input("Máximo 40! Digite novamente: "))
    total += alunos
print(f"Média: {total / qtd:.1f}")