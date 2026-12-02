import pandas as pd
import os

# 1. Encontra a pasta onde o script exercicio4.py está salvo
pasta_atual = os.path.dirname(os.path.abspath(__file__))
caminho_arquivo = os.path.join(pasta_atual, "dados_carros.csv")

# 2. Carrega os dados da planilha
try:
    df = pd.read_csv(caminho_arquivo)
except FileNotFoundError:
    print(f"❌ Não achei o arquivo 'dados_carros.csv' na pasta: {pasta_atual}")
    print(f"Arquivos disponíveis nesta pasta: {os.listdir(pasta_atual)}")
    exit()

# 3. Limpa possíveis espaços em branco nos textos das colunas
df['company'] = df['company'].astype(str).str.strip()

# 4. Filtra apenas as linhas onde a montadora (company) é a toyota
carros_toyota = df[df['company'].str.lower() == 'toyota']

# 5. Exibe os resultados formatados na tela
print("\n" + "="*50)
print(f"🚗 DETALHES DOS CARROS DA TOYOTA ({len(carros_toyota)} encontrados)")
print("="*50)
print(carros_toyota.to_string(index=False))
print("="*50 + "\n")
