num1 = float(input("digite primeiro numero: "))
num2 = float(input("digite segundo numero: "))

print("1 - soma")
print("2 - substração")
print("3 - multiplicação")
print("4 - divisão")

qual_opcao = input('Escolha uma opção: ')
if qual_opcao =='1':
    resul = num1 + num2 
    print(f"o resultado é: {resul}")
elif qual_opcao =='2':
    result = num1 - num2
    print(f'o resultado é: {result}')
elif qual_opcao =='3':
    resulta = num1 * num2
    print(f'o resultado é: {resulta:.2f}')
elif qual_opcao =='4':
    resultad = num1 / num2
    print(f'o resultado é: {resultad:.2f}')


