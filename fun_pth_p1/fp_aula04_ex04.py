#autor: Eduarda michele

idade=int(input("Digite sua idade: "))
bebida=input("Consumiu álcool? (sim/não): ")

if idade >=18 and bebida != "sim":
    print("Você pode dirigir!")
else:
    print("Você não pode dirigir.")