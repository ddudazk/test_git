nota1 = float(input('Digite a nota primeira do aluno: '))

if nota1 >=9 and nota1 <=10:
    print(f'Aluno aprovado! {nota1} MUITO BEM, aprovado')

elif nota1 >=6 and nota1 <=9:
    print(f'Aluno reprovado! {nota1} tudo pode melhorar, não desista')

else:
    print("Reprovado, melhore")