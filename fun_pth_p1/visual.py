#Autor: Eduarda Martins
# Projeto Padrão - visual]

# instalar o pacote do customtkinter
# pip install customtkinter

# importação da biblioteca
import customtkinter as ctk

#configurações visuais
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

janela = ctk.CTk()
janela.geometry('800x600')
janela.title('Calculo do IMC')

def calcular():
    altura = float(entrada_altura.get())
    peso = float(entrada_peso.get())
    imc = peso / (altura**2)

    if imc < 18.5:
        classificacao = 'Abaixo do peso'
    elif imc < 24.9:
        classificacao = 'Peso normal'
    elif imc <30:
        classificacao = 'Acima do peso'
    else:
        classificacao = 'Obesso'
    resultado_label.configure(text=f'Seu imc é: {imc:.2f} - sua classificação é {classificacao}')


#criação de elemntos da tela
entrada_altura = ctk.CTkEntry(janela,
                       width=360,
                       height=40,
                       font=('Arial',12),
                        placeholder_text="Digite sua altura em metros: ")
entrada_altura.pack(pady=20)

entrada_peso = ctk.CTkEntry(janela,
                        width=360,
                       height=40,
                       font=('Arial',12),
                       placeholder_text='Digite seu peso: ')
entrada_peso.pack(pady=20)

resultado_botao = ctk.CTkButton(janela, 
                                 width=360,
                                height=40,
                                 font=('Arial',12),
                                 command=calcular,
                                 corner_radius=8,
                                text='Calcular')
resultado_botao.pack(pady=20)
resultado_label=ctk.CTkLabel(janela, text='')
resultado_label.pack(pady=20)




janela.mainloop()