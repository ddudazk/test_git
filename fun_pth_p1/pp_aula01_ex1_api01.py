import requests
url = f'https://economia.awesomeapi.com.br/last/USD-BRL'
resposta = requests.get(url)
dados = resposta.json()

valor_dolar = dados ['USBBRL']['bid']

print(f'Cotação atual do dólar: {valor_dolar}')