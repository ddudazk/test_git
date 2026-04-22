import requests

latitude = input('Digite a latitude:')
longitude = input('Digite a longitude:')
url = f'https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m&hourly=temperature_2m,relative_humidity_2m,wind_speed_10m'
resposta = requests.get(url)
dados = resposta.json()

print(f'temperature{dados["current"]["temperature_2m"]}')
print()
print(f'wind_speed {dados["current"]["wind_speed_10m"]}')
