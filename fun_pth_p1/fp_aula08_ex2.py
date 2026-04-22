import requests

cep = input('Digite seu cep: ')

url = f'https://viacep.com.br/ws/{cep}/json/'
resposta = requests.get(url)
dados = resposta.json()

print(f'logradouro: {dados['logradouro:']}')
print(f'bairro: {dados['bairro:']}')
print(f'cidade: {dados['localidade:']}')
print(f'UF: {dados['uf:']}')