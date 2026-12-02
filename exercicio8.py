import pandas as pd
import os

# 1. Encontra a pasta onde o script exercicio8.py está salvo
pasta_atual = os.path.dirname(os.path.abspath(__file__))
caminho_arquivo = os.path.join(pasta_atual, "dados_carros.csv")

# 2. Carrega os dados da planilha
try:
    df = pd.read_csv(caminho_arquivo)
except FileNotFoundError:
    print(f"❌ Não achei o arquivo 'dados_carros.csv' na pasta: {pasta_atual}")
    print(f"Arquivos disponíveis nesta pasta: {os.listdir(pasta_atual)}")
    exit()

# 3. Garante que a coluna de preço seja numérica para ordenar corretamente
df['price'] = pd.to_numeric(df['price'], errors='coerce')

# 4. Ordena o DataFrame pelo preço
# Use ascending=False para ver do mais caro ao mais barato
# Use ascending=True se quiser ver do mais barato ao mais caro
df_ordenado = df.sort_values(by='price', ascending=False)

# 5. Exibe os resultados formatados na tela (mostrando as principais colunas)
print("\n" + "="*75)
print("🏎️  TODOS OS CARROS ORDENADOS PELO PREÇO (DO MAIS CARO AO MAIS BARATO)")
print("="*75)
colunas_principais = ['company', 'body-style', 'horsepower', 'average-mileage', 'price']
print(df_ordenado[colunas_principais].to_string(index=False, formatters={'price': 'R$ {:,.2f}'.format}))
print("="*75 + "\n")
