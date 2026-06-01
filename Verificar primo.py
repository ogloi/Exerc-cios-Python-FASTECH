# Exercício 14 - Verificar primo
num = int(input("Digite um número: "))
primo = num >= 2 and all(num % i != 0 for i in range(2, int(num**0.5) + 1))
print(f"{num} {'é' if primo else 'não é'} primo.")