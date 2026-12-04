# TESTE COM TK v0
import requests
# TKinter - Biblioteca para recursos de Interfaces Gráficas
from tkinter import *

# Base: Código que faz cotações automáticas com requests
def pegar_cotacoes():
    requisicao = requests.get("https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL")

    requisicao_dic = requisicao.json()

    cotacao_dolar = requisicao_dic['USDBRL']['bid']
    cotacao_euro = requisicao_dic['EURBRL']['bid']
    cotacao_btc = requisicao_dic['BTCBRL']['bid']

    texto = f'''
    Dólar: {cotacao_dolar}
    Euro: {cotacao_euro}
    BTC: {cotacao_btc}'''

    # Adicionando a variável texto
    texto_cotacoes["text"] = texto

# Criando a janela
janela = Tk()
janela.title("Cotação")
janela.geometry("400x400")

texto_inicial = Label(janela,text="Aperte o botão")
texto_inicial.grid(column=0, row=0, padx=10, pady=10)

botao = Button(janela,text="Aperte aqui",command = pegar_cotacoes)
botao.grid(column=0, row=1, padx=10, pady=10)

texto_cotacoes = Label(janela,text="")
texto_cotacoes.grid(column=0, row=2, padx=10, pady=10)

janela.mainloop()
