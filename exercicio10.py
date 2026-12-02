import pandas as pd

# 1. Criação do primeiro DataFrame (Preços)
car_price = {
    'Company': ['Toyota', 'Honda', 'Bmw', 'Audi'], 
    'Price': [23845, 17995, 135925, 71400]
}
df_price = pd.DataFrame(car_price)

# 2. Criação do segundo DataFrame (Cavalos de Potência)
car_horsepower = {
    'Company': ['Toyota', 'Honda', 'Bmw', 'Audi'], 
    'horsepower': [141, 89, 182, 102]
}
df_horsepower = pd.DataFrame(car_horsepower)

# 3. Mescla os dois DataFrames com base na coluna 'Company'
# Isso anexa a coluna 'horsepower' ao lado das colunas do df_price
df_resultado = pd.merge(df_price, df_horsepower, on='Company')

# 4. Exibe os resultados na tela
print("\n📋 DATAFRAME 1 (Preços):")
print(df_price.to_string(index=False))

print("\n📋 DATAFRAME 2 (Potência):")
print(df_horsepower.to_string(index=False))

print("\n" + "="*45)
print("🤝 DATAFRAME FINAL MESCLADO (MERGE):")
print("="*45)
print(df_resultado.to_string(index=False))
print("="*45 + "\n")
