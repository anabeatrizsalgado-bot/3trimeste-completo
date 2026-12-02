import pandas as pd
import os

# 1. Encontra a pasta onde o script exercicio6.py está salvo
pasta_atual = os.path.dirname(os.path.abspath(__file__))
caminho_arquivo = os.path.join(pasta_atual, "dados_carros.csv")

# 2. Carrega os dados da planilha
try:
    df = pd.read_csv(caminho_arquivo)
except FileNotFoundError:
    print(f"❌ Não achei o arquivo 'dados_carros.csv' na pasta: {pasta_atual}")
    print(f"Arquivos disponíveis nesta pasta: {os.listdir(pasta_atual)}")
    exit()

# 3. Limpa espaços e garante que a coluna de preço seja numérica
df['company'] = df['company'].astype(str).str.strip()
df['price'] = pd.to_numeric(df['price'], errors='coerce')

# 4. Remove linhas onde o preço está vazio (NaN) para não atrapalhar o agrupamento
df_com_preco = df.dropna(subset=['price'])

# 5. Agrupa por empresa e encontra o índice do carro mais caro de cada uma
indices_mais_caros = df_com_preco.groupby('company')['price'].idxmax()

# 6. Filtra o DataFrame original usando esses índices e seleciona as colunas desejadas
resultado = df_com_preco.loc[indices_mais_caros, ['company', 'body-style', 'horsepower', 'price']]

# 7. Ordena o resultado do maior preço para o menor
resultado = resultado.sort_values(by='price', ascending=False)

# 8. Exibe os resultados formatados na tela
print("\n" + "="*65)
print("🏆 MAIOR PREÇO DE CARRO DE CADA EMPRESA")
print("="*65)
print(resultado.to_string(index=False, formatters={'price': 'R$ {:,.2f}'.format}))
print("="*65 + "\n")
