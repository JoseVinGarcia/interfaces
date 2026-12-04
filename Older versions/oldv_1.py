# TESTE COM TK v1
import tkinter as tk
from tkinter import messagebox, simpledialog, filedialog

# Criando a janela
janela = tk.Tk()

# Mensagens Pop-Up
messagebox.showerror("Erro!", "Esse é um erro")
messagebox.showinfo("Info", "Essa é uma info")
messagebox.showwarning("Aviso!", "Esse é um aviso")

nome = simpledialog.askstring("Seu nome", "Escreva seu nome!")

# Printa o nome só se não for vazio
if nome:
    print(f"Bem vindo {nome}")

# Pegar um arquivo
# O askdialog tem metodos tanto para solicitar pasta como arquivos, e salvar também
arquivo = filedialog.askopenfilename(
    # Parametros opcionais
    title = "Selecione os arquivos",
    filetypes = [("Arquivos de texto","*.txt"),("Todos","*.*")]
)

print(arquivo)
