# Exercício 16 - Tabuada personalizada
num = int(input("Tabuada de: "))
inicio = int(input("Começar por: "))
fim = int(input("Terminar em: "))
if fim < inicio:
    print("Erro: final menor que inicial!")
else:
    for i in range(inicio, fim + 1):
        print(f"{num} x {i} = {num * i}")