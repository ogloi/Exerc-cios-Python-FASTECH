# Exercício 11 - Caixa registradora
while True:
    total = 0
    produto = 1
    print("Lojas Tabajara")
    while True:
        valor = float(input(f"Produto {produto}: R$ "))
        if valor == 0:
            break
        total += valor
        produto += 1
    print(f"Total: R$ {total:.2f}")
    dinheiro = float(input("Dinheiro: R$ "))
    print(f"Troco: R$ {dinheiro - total:.2f}")
    if input("Próxima compra? (s/n): ") != 's':
        break