peso = float(input('Digite o seu peso em Kg'))
ml_por_kilo = int(input('Digite o valor de ml por kilo (padrão 35)'))
resultado = peso * ml_por_kilo
conversao_litros = resultado / 1000
print (f'Você deve ingerir {conversao_litros} litros por dia')