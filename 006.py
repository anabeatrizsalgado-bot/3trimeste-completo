itens = ["pizza", "suco", "bolo", "refrigerante"]
precos = [10, 5, 7, 8]

# 1. Mostrar os itens do cardápio e seus preços
print("--- CARDÁPIO DA CANTINA ---")
for i in range(len(itens)):
  print(f"{i} - {itens[i]}: R$ {precos[i]:.2f}")
print("---------------------------")

total = 0

# 2. Permitir, com while, que os usuários escolham os itens pelo número
escolha = int(input("Digite o número do item desejado (ou -1 para encerrar): "))

# 3. Encerrar a escolha ao digitar -1
while escolha != -1:
  if 0 <= escolha < len(itens):
    # 4. Somar o valor de cada item escolhido
    total += precos[escolha]
    print(f"{itens[escolha]} adicionado! Subtotal: R$ {total:.2f}")
  else:
    print("Opção inválida! Tente novamente.")

  escolha = int(
      input("Digite o número do próximo item (ou -1 para encerrar): ")
  )

# 5. Mostrar o valor total da compra
print(f"\nCompra encerrada. Valor total a pagar: R$ {total:.2f}")