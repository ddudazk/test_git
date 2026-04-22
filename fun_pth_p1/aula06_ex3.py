
# Autor Eduarda Martins
#fatorial com loop while
# usuário digitou 5
num = int(input('Digite o número: '))
fatorial = 1


#5 4 3 2 1
while num > 0:
    #fatorial 5! = 5*4*3*2*1
    fatorial = fatorial * num 
    num = num -1 
    print(f'Variável num vale: {num} e o falotial vale {fatorial}')
print("Fatorial", fatorial)