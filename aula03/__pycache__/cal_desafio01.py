import customtkinter
app = customtkinter.CTk()
customtkinter.set_appearance_mode("dark")
app.geometry('600x800')
app.title("Calculadora")

titulo=customtkinter.CTkLabel(
    app,
    text_color="#3153FC" ,
    text="Bem-vindo, para iniciar:",
    font=("Courier New",30)
    )
titulo.pack()

titulo=customtkinter.CTkLabel(
    app,
    text_color="#4492FF" ,
    text="Infome seu peso",
    font=("Arial",20)
    )
titulo.pack(pady=17)

nome_entry=customtkinter.CTkEntry(
    app,
	width=500,
	height=55
)
nome_entry.pack(pady=20)

botao=customtkinter.CTkButton(
	app,
	text="Calcular",
	width=300,
	height=50
)
botao.pack()
app.mainloop()