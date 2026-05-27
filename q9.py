n = int(input("Digite o número de degraus da escada invertida: "))
for i in range(n, 0, -1):
    for j in range(i):
        print("*", end="")
    print()