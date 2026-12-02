import pandas as pd

# 1. Criação do primeiro DataFrame (German Cars)
german_cars_data = {
    'company': ['ford', 'mercedes', 'bmw', 'audi'], 
    'price': [23845, 135925, 171995, 71400]
}
df_german = pd.DataFrame(german_cars_data)

# 2. Criação do segundo DataFrame (Japanese Cars)
# Adicionado None ao final dos preços para fechar os 4 elementos exigidos pelo pandas
japanese_cars_data = {
    'company': ['toyota', 'honda', 'nissan', 'mitsubishi'], 
    'price': [29995, 23600, 58900, None]
}
df_japanese = pd.DataFrame(japanese_cars_data)

# 3. Concatena os dois DataFrames verticalmente (um embaixo do outro)
# ignore_index=True organiza os índices de 0 a 7 de forma contínua
df_final = pd.concat([df_german, df_japanese], ignore_index=True)

# 4. Exibe o resultado final unificado na tela
print("\n" + "="*40)
print("🌐 DATAFRAME CONCATENADO (Alemães + Japoneses):")
print("="*40)
print(df_final.to_string(index=False))
print("="*40 + "\n")
