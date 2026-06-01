# Exercício 3 - Primos entre 1 e N
n = int(input("Digite N: "))
divisoes = 0
for num in range(2, n + 1):
    primo = True
    i = 2
    while i * i <= num:
        divisoes += 1
        if num % i == 0:
            primo = False
            break
        i += 1
    if primo:
        print(num)
print(f"Divisões realizadas: {divisoes}")