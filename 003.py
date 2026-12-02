# pizza - 10.00
#
# suco - 5.00
#
# bolo - 7.00
#
# refrigerante - 8.00
#
# Valor Total: 30.00

itens = ["pizza", "suco", "bolo", "refrigerante"]
precos = [10.00, 5.00, 7.00, 8.00]

print("Cardápio:")

# Calculamos o limite com base na quantidade de itens (4 itens)
quantidade_itens = len(itens)

# O range vai de 1 até quantidade_itens (1 até 4)
for i in range(1, quantidade_itens + 1):
    print(f"{i} - {itens[i - 1]}: R$ {precos[i - 1]:.2f}")

total = sum(precos)
print(f"\nValor total: R$ {total:.2f}")

# --- Nova parte: Processando as notas ---
notas = [10, 3, 5]
media = sum(notas) / len(notas)

print("-" * 30)
print(f"Notas recebidas: {notas}")
print(f"Média das notas: {media:.2f}")