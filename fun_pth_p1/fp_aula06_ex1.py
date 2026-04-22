#Autor: Eduarda Martins
#loop for - tabulada

num = int(input('Digite a tabuada desejada: '))

for i in range (1,11): 
    resultado = num*i
    print(num, ' x ',i,'=', resultado)