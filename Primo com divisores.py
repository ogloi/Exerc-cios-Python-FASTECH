# Exercício 2 - Primo com divisores
num = int(input("Digite um número: "))
divisores = []
for i in range(2, num):
    if num % i == 0:
        divisores.append(i)
if divisores:
    print(f"{num} não é primo. Divisível por: {divisores}")
else:
    print(f"{num} é primo.")