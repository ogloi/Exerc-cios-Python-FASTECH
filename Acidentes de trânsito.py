# Exercício 20 - Acidentes de trânsito
cidades = []
for i in range(5):
    cod = int(input("Código da cidade: "))
    veic = int(input("Nº de veículos: "))
    acid = int(input("Nº de acidentes: "))
    cidades.append((cod, veic, acid))
indices = [(c[2] / c[1], c[0]) for c in cidades]
print(f"Maior índice: cidade {max(indices)[1]}")
print(f"Menor índice: cidade {min(indices)[1]}")
print(f"Média de veículos: {sum(c[1] for c in cidades) / 5:.1f}")
menos2000 = [c for c in cidades if c[1] < 2000]
if menos2000:
    print(f"Média acidentes (<2000 veículos): {sum(c[2] for c in menos2000) / len(menos2000):.1f}")