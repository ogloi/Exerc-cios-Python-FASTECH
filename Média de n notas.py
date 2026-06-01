# Exercício 4 - Média de N notas
n = int(input("Quantas notas? "))
soma = 0
for i in range(n):
    nota = float(input("Nota: "))
    soma += nota
print(f"Média: {soma / n:.2f}")