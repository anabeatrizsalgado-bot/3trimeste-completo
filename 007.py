itens = ["pizza", "suco", "bolo", "refrigerante"]  #[cite: 1]
precos = [10, 5, 7, 8]  #[cite: 1]

for i, item in enumerate(itens):  #[cite: 1, 2]
  print(i, item, precos[i])  #[cite: 1, 2]

total = 0  #[cite: 1]
escolha = int(input("Escolha o número do item (-1 para sair): "))  #[cite: 1]

while escolha != -1:  #[cite: 1]
  total += precos[escolha]  #[cite: 1]
  escolha = int(input("Escolha o número do item (-1 para sair): "))  #[cite: 1]

print("Total:", total)  #[cite: 1]3

# listas e Laços
