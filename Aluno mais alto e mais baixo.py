# Exercício 18 - Salário anual
salario = float(input("Salário inicial: R$ "))
perc = 1.5
for ano in range(1996, 2025):
    salario *= (1 + perc / 100)
    if ano >= 1997:
        perc *= 2
print(f"Salário atual: R$ {salario:.2f}")