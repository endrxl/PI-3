numero = input("Digite um número inteiro positivo: ")

qtd_num = 0
qtd_let = 0

for char in numero:
    if char.isdigit():
        qtd_num += 1
    elif char.isalpha():
        qtd_let += 1

if qtd_let == 0:
    print(f"A quantidade total de números é: {qtd_num}")
else:
    print("Parece que você escreveu mais que apenas números...")
    print()
    print(f"A quantidade de caracteres é: {qtd_let + qtd_num}")
    print(f"A quantidade total de números é: {qtd_num}")
    print(f"A quantidade total de letras é: {qtd_let}")