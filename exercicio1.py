import pandas as pd

# Use o nome exato do arquivo (com espaços e hífen)
df = pd.read_csv('dados_carros.csv')

print(df.head(5))