# Exercício 12 - Fatorial
n = int(input("Fatorial de: "))
fat = 1
for i in range(n, 0, -1):
    fat *= i
print(f"{n}! = {' . '.join(str(i) for i in range(n, 0, -1))} = {fat}")