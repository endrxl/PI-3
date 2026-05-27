numeros = []
for i in range(1,6):
    numeros.append(int(input(f"Digite o {i}º número: ")))
    print()
print("O maior número escrito é:", max(numeros))
print("O menor número escrito é:", min(numeros))
print("A média dos números escritos é:", sum(numeros) / 5)