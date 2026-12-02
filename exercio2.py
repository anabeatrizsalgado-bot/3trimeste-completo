import pandas as pd
from pathlib import Path

# 1. Define o caminho do arquivo
pasta_atual = Path(__file__).parent
caminho_csv = pasta_atual / 'carros.csv'

# 2. Carrega o conjunto de dados
print("Carregando os dados...")
df = pd.read_csv(caminho_csv)

print(f"Formato original: {df.shape[0]} linhas e {df.shape[1]} colunas.")

# --- ETAPAS DE LIMPEZA ---

# 3. Remove linhas duplicadas
df = df.drop_duplicates()
print("Duplicatas removidas.")

# 4. Remove linhas onde TODOS os valores são nulos (vazios)
df = df.dropna(how='all')
print("Linhas totalmente vazias removidas.")

# 5. (Opcional) Remove colunas que estão totalmente vazias
df = df.dropna(axis=1, how='all')

# 6. (Opcional) Padroniza os nomes das colunas (tudo minúsculo, sem espaços)
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

print(f"Formato após limpeza: {df.shape[0]} linhas e {df.shape[1]} colunas.")


# --- ATUALIZAR O ARQUIVO ---

# 7. Salva o DataFrame limpo de volta no arquivo CSV
# O index=False evita que o pandas crie uma coluna extra com os números das linhas
df.to_csv(caminho_csv, index=False)

print(f"Sucesso! O arquivo '{caminho_csv.name}' foi atualizado com os dados limpos.")

print(df.columns)
