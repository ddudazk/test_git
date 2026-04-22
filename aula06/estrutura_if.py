# idade = int(input('Digite sua idade: '))

# if idade >= 18: 
#     print('Acesso liberado, você pode entrar na festa!')

# else:
#     print('Acesso negado, você não pode entar na festa!')

temp = float(input('Digite a temperatura: '))
#muito quente: maior que 27
if temp < 18: #frio: menor que 18
    print('A Temperatura considerada é muito frio!')
elif temp >=18 and temp <24: #Ambiente: maior ou igual a 18 até 24
    print('A Temperatura considerada é ambiente!')
elif temp >= 24 and temp <27: #quente: maior ou igual a 24 e 27
    print('A temperatura está quente!')
elif temp >=27:
    print('A Temperatura considerada é muito qunete! ')

