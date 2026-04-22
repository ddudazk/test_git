import requests
real = float(input('Digite o valor em reais:'))
url = f'https://economia.awesomeapi.com.br/last/USD-BRL'

resposta = requests.get(url)

dados = resposta.json()
dolar = float(dados["USDBRL"]["bid"])
conversao = real / dolar


print(f'com R$ {real:.2f} você terá U${conversao:.2f}')