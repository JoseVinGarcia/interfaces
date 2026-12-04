# TESTE COM TK v2
import tkinter as tk
from tkinter.font import Font

janela = tk.Tk()

janela.title("Sistema de Cadastro de Usuários")
janela.geometry("900x600")

# Criar o titulo
# Na fonte podemos usar o basico font =("Arial",22) ou por isso tudo junto no font = 
fonte_titulo = Font(size=22,weight="bold",family="Arial")
titulo = tk.Label(text = "Titulo", font = fonte_titulo)

# posicionar ele na janela (Automaticamente embaixo do outro)
# Passamos uma tupla com 2 valores que é o padding acima e abaixo do item 
titulo.pack(pady=(10,10))

janela.mainloop()
