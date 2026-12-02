import pandas as pd
import os

# 1. Encontra a pasta onde o script exercicio5.py está salvo
pasta_atual = os.path.dirname(os.path.abspath(__file__))
caminho_arquivo = os.path.join(pasta_atual, "dados_carros.csv")

# 2. Carrega os dados da planilha
try:
    df = pd.read_csv(caminho_arquivo)
except FileNotFoundError:
    print(f"❌ Não achei o arquivo 'dados_carros.csv' na pasta: {pasta_atual}")
    print(f"Arquivos disponíveis nesta pasta: {os.listdir(pasta_atual)}")
    exit()

# 3. Limpa espaços em branco e padroniza os nomes das empresas
df['company'] = df['company'].astype(str).str.strip()

# 4. Conta a quantidade de carros por empresa
contagem_carros = df['company'].value_counts()

# 5. Exibe os resultados formatados na tela
print("\n" + "="*40)
print("📊 TOTAL DE CARROS POR EMPRESA")
print("="*40)
for empresa, total in contagem_carros.items():
    print(f"🏢 {empresa.ljust(15)} : {total} carro(s)")
print("="*40 + "\n")
