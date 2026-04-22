#Autor = Eduarda Martins 

filmes = ['Telefone preto', 'Homem-Aranha', 'panico','velozes e furiosos']
print(filmes[2])

filmes.append('Star wars')
print(filmes)
#inserir filme na posição 2 - 
filmes.insert(2,'jonh wick') 
print(filmes)
#listar e ordem alfabética
filmes.sort()
print(filmes)
print(*filmes, sep=' |')