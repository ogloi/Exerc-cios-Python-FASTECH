# Exercício 15 - Listar primos até N
n = int(input("Digite N: "))
for num in range(2, n + 1):
    if all(num % i != 0 for i in range(2, int(num**0.5) + 1)):
        print(num)