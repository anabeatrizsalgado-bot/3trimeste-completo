import pandas as pd
import os

# 1. Encontra a pasta onde o script exercio3.py está salvo
pasta_atual = os.path.dirname(os.path.abspath(__file__))
caminho_arquivo = os.path.join(pasta_atual, "dados_carros.csv")

# 2. Carrega os dados da planilha de forma segura
try:
    df = pd.read_csv(caminho_arquivo)
except FileNotFoundError:
    # Caso o nome do arquivo seja diferente, ele tenta listar os arquivos para te ajudar
    print(f"❌ Não achei o arquivo 'dados_carros.csv' na pasta: {pasta_atual}")
    print(f"Arquivos disponíveis nesta pasta: {os.listdir(pasta_atual)}")
    exit()

# 3. Converte a coluna de preço para número (ignora linhas vazias ou textos)
df['price'] = pd.to_numeric(df['price'], errors='coerce')

# 4. Encontra a linha com o maior preço
indice_mais_caro = df['price'].idxmax()

# 5. Busca a montadora (company) e o preço correspondente
montadora = df.loc[indice_mais_caro, 'company']
preco = df.loc[indice_mais_caro, 'price']

# 6. Exibe o resultado na tela
print("\n" + "="*36)
print("🏆 VEÍCULO MAIS CARO DA PLANILHA")
print(f"🏢 Montadora: {montadora}")
print(f"💰 Preço: {preco}")
print("="*36 + "\n")


