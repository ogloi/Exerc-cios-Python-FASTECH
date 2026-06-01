# Exercício 6 - Eleição
total = int(input("Total de eleitores: "))
v1 = v2 = v3 = 0
for i in range(total):
    voto = int(input("Vote (1, 2 ou 3): "))
    if voto == 1:
        v1 += 1
    elif voto == 2:
        v2 += 1
    else:
        v3 += 1
print(f"Candidato 1: {v1}  Candidato 2: {v2}  Candidato 3: {v3}")