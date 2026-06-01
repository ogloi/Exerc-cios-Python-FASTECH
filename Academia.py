# Exercício 17 - Academia
clientes = []
while True:
    cod = int(input("Código (0 para sair): "))
    if cod == 0:
        break
    alt = float(input("Altura (m): "))
    pes = float(input("Peso (kg): "))
    clientes.append((cod, alt, pes))
alto  = max(clientes, key=lambda c: c[1])
baixo = min(clientes, key=lambda c: c[1])
gordo = max(clientes, key=lambda c: c[2])
magro = min(clientes, key=lambda c: c[2])
print(f"Mais alto: {alto[0]} ({alto[1]}m)  Mais baixo: {baixo[0]} ({baixo[1]}m)")
print(f"Mais gordo: {gordo[0]} ({gordo[2]}kg)  Mais magro: {magro[0]} ({magro[2]}kg)")
print(f"Média altura: {sum(c[1] for c in clientes)/len(clientes):.2f}m")
print(f"Média peso: {sum(c[2] for c in clientes)/len(clientes):.1f}kg")