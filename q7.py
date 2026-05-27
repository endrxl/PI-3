num_div = []

for i in range(1,9):
    num = int(input(f"Digite o {i}º número: "))
    
    if num % 4 == 0:
        num_div.append(num)

print()
print("Números divisíveis por 4 no conjunto:")
print(*num_div, sep=", ")   