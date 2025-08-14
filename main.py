import requests 
from datetime import datetime
import pandas as pd

# URL da para obter o preço da Bitcoin
url = "https://api.coinbase.com/v2/prices/spot"

# Requisição GET para a API
response = requests.get(url)
data = response.json()
# Extrair os dados que eu quero 
preco = float(data['data'] ['amount'])
ativo = data['data'] ['base']
moeda =  data ['data'] ['currency']
horario_de_coleta = datetime.now()

df = pd.DataFrame([{
  'ativo': ativo,
  'moeda': moeda,
  'preco': preco,
  'horario_de_coleta': horario_de_coleta
}])

df.to_csv('preco_bitcoin.csv', mode='a', header=False, index=False)
df.to_parquet('preco_bitcoin.parquet')
