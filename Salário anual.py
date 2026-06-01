# Exercício 19 - Aluno mais alto e mais baixo
alunos = []
for i in range(10):
    num = int(input("Número do aluno: "))
    alt = int(input("Altura (cm): "))
    alunos.append((num, alt))
alto  = max(alunos, key=lambda a: a[1])
baixo = min(alunos, key=lambda a: a[1])
print(f"Mais alto: aluno {alto[0]} ({alto[1]}cm)")
print(f"Mais baixo: aluno {baixo[0]} ({baixo[1]}cm)")