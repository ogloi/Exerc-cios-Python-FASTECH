# Exercício 8 - Coleção de CDs
n = int(input("Quantidade de CDs: "))
total = 0
for i in range(n):
    valor = float(input("Valor do CD: "))
    total += valor
print(f"Total: R$ {total:.2f}  Média: R$ {total / n:.2f}")