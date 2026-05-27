num = input("Número: ")
dig = input("Dígito (0 - 9): ")
qtd_digs = 0

for d in num:
    if d == dig:
        qtd_digs += 1
        
print()
print(f"O dígito {dig} aparece {qtd_digs} vezes no número.")