#importar as bibliotecas
import customtkinter

#configurar temas de aplicação
customtkinter.set_appearance_mode("dark")
customtkinter.set_default_color_theme("dark-blue")

#Criar janela principal
app = customtkinter.CTk() 

# configurar a janela
app.geometry ("400x300")
app.title("Calculadora de ingestão de água")

#Definição das funções 
def calcular ():
    #pegar o valor digitado de peso
    peso=float(entrada_peso.get())
    #multiplicar o valor do peso por 35ml
    resultado = peso * 35
    #converter o valor em litros 
    resultado_litros = resultado / 1000
    resultado_litros = resultado
    #informar o resultado ao usuário
    label_resultado.configure(text=f'Você precisa beber {resultado_litros} litros de água')


    

#Criar os componentes da interface
label_titulo= customtkinter.CTkLabel(
    app,
    text="Ingestão ideial de água",
    text_color="#ffadfe",
    font=("times New Roman",30)
    )

label_peso= customtkinter.CTkLabel(
    app,
    text="Digite seu peso",
    font=('Fira Code',20),
    text_color="#da30d7"
     )

entrada_peso = customtkinter.CTkEntry(app)


label_resultado=customtkinter.CTkLabel(
    app,
    text="O resultado aparecerá aqui",
    text_color="#9d059b"
    ) 

entrada=customtkinter.CTkEntry(app)

botao_calcular=customtkinter.CTkButton(
    app,
    text="Calcular",
    command=calcular,
     width=300,
    height=40
)

#Organização do layout
label_titulo.pack()
label_peso.pack()
entrada_peso.pack(pady=(20,18))
botao_calcular.pack(pady=(18,20))
label_resultado.pack()
#inicial a aplicação
app.mainloop()
