import pandas as pd
import os

# 1. Encontra a pasta onde o script exercicio7.py está salvo
pasta_atual = os.path.dirname(os.path.abspath(__file__))
caminho_arquivo = os.path.join(pasta_atual, "dados_carros.csv")

# 2. Carrega os dados da planilha
try:
    df = pd.read_csv(caminho_arquivo)
except FileNotFoundError:
    print(f"❌ Não achei o arquivo 'dados_carros.csv' na pasta: {pasta_atual}")
    print(f"Arquivos disponíveis nesta pasta: {os.listdir(pasta_atual)}")
    exit()

# 3. Limpa espaços e garante que a coluna de quilometragem seja numérica
df['company'] = df['company'].astype(str).str.strip()
df['average-mileage'] = pd.to_numeric(df['average-mileage'], errors='coerce')

# 4. Agrupa por empresa e calcula a média da quilometragem
media_quilometragem = df.groupby('company')['average-mileage'].mean()

# 5. Ordena o resultado da maior média para a menor
media_quilometragem = media_quilometragem.sort_values(ascending=False)

# 6. Exibe os resultados formatados na tela
print("\n" + "="*45)
print("📊 QUILOMETRAGEM MÉDIA POR FABRICANTE")
print("="*45)
for empresa, media in media_quilometragem.items():
    # .2f serve para mostrar apenas 2 casas decimais após a vírgula
    print(f"🏢 {empresa.ljust(15)} : {media:.2f} milhas/galão (ou km)")
print("="*45 + "\n")

