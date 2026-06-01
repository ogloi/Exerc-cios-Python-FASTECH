# Questão 1 - Números primos
num = int(input("Digite um número inteiro: "))
 
primo = True
 
if num < 2:
    primo = False
else:
    for i in range(2, num):
        if num % i == 0:
            primo = False
            break
 
if primo:
    print(f"{num} é primo.")
else:
    print(f"{num} não é primo.")