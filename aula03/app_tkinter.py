import customtkinter  #importa a biblioteca

customtkinter.set_appearance_mode("dark")
customtkinter.set_default_color_theme("blue")
app = customtkinter.CTk()  #Cria uma tela principal
app.geometry('600x400')  #Ajustar o tamanho da tela
app.title('Primeira tela em Tkinter')  #título do software

titulo=customtkinter.CTkLabel(
    app,
    text="Ingestão Diária de Água", 
    text_color="#4587E4" ,
    font=('Arial' , 30) 
    )
titulo.pack() # Manda o label mostrar na tela
#Área de desenvolvimento
btn_calcular=customtkinter.CTkButton(
    app,
    text="Calcular",
    fg_color="#4291EB" ,
    width=350,
    height=25
    )
btn_calcular.pack()

nome_entry=customtkinter.CTkEntry(
    app,
	width=500,
	height=12
)
nome_entry.pack()
app.mainloop() #Garante que o software rode em loop
