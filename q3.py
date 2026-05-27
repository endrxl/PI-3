numeros = []
for i in range(1, 21):
    numeros.append(float(input(f"Digite o {i}º número: ")))
print()
print("A média dos números é: ", sum(numeros) / 20)