# Exercício 13 - Temperaturas
temps = []
while True:
    t = input("Temperatura (Enter para sair): ")
    if t == "":
        break
    temps.append(float(t))
print(f"Menor: {min(temps)}  Maior: {max(temps)}  Média: {sum(temps)/len(temps):.1f}")