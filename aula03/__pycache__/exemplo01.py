import customtkinter

customtkinter.set_appearance_mode("dark")
customtkinter.set_default_color_theme("blue")

app=customtkinter.CTk()

app.geometry("400x300")
app.title("Calculadora")

botao=customtkinter.CTkButton(app,text="Clique aqui")
botao.pack(pady=20)

app.mainloop()