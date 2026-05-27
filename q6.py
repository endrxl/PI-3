lista_consumo = []

for i in range(1, 8):
    qtd_materia = float(input(f"Informe o consumo de matéria-prima do produto {i} (Kg): "))
    lista_consumo.append(qtd_materia)

total_kg = sum(lista_consumo)
maior_kg = max(lista_consumo)
produto_maior = lista_consumo.index(maior_kg) + 1

print()
print(f"Total de matéria-prima consumida: {total_kg} Kg")
print(f"O produto com maior consumo foi o Produto {produto_maior}")
print(f"Quantidade consumida: {maior_kg} Kg")