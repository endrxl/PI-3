vendas = []
for i in range(1, 7):
    venda = float(input(f"Digite a venda do mês {i}: "))
    vendas.append(venda)

total = sum(vendas)
media = total / 6

meses_acima = 0

for venda in vendas:
    if venda > media:
        meses_acima += 1

print()
print(f"Total vendido: R$ {total:.2f}")
print(f"Média mensal: R$ {media:.2f}")
print(f"Meses acima da média: {meses_acima}")