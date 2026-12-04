import customtkinter as ctk

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue") # Tudo minusculo

# Atenção para o CT maiusculo, porém usaremos uma classe para fazer essa tela
# janela = ctk.CTk()
# janela.mainloop()

# Subclasse criada do tipo janela (O CTk já é uma classe)
class Aplicativo(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title('Sistema de cadastro de cliente')
        self.geometry("900x600")

        # CRIANDO DIVISÃO DA TELA
        # 1 > expande junto com a tela
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Parte lateral - Usamos frame pois será estático
        self.barra_lateral = ctk.CTkFrame(self, width = 200)
        self.barra_lateral.grid(row=0,column=0,sticky='nsew') # NS é north south east west (Os lados que a janela ficará grudada)

        # Parte principal - Usamos TabView para as diferentes abas
        self.janela_abas = ctk.CTkTabview(self, width = 400)
        self.janela_abas.grid(row=0,column=1,sticky="nsew",padx = 10)

        # PREENCHER AS PARTES/ABAS
        # Aba Lateral
        self.construirAbaLateral()
        # Aba Perfil
        self.construirAbaPerfil()
        # Aba Preferencias
        self.construirAbaPreferencias()
        # Aba Sistemas
        self.construirAbaSistemas()

        self.construirTela()

    def construirTela(self):
        pass

    def construirAbaLateral(self):
        self.titulo = ctk.CTkLabel(self.barra_lateral,
                                   text="Meu App",
                                   font=ctk.CTkFont(size=24,weight="bold"))
        self.titulo.pack(pady=(30,10),padx=(20,20))

        self.botao = ctk.CTkButton(self.barra_lateral,
                                   text="Dashboard Principal")
        self.botao.pack(padx=(20,20))

        self.switch_mododark = ctk.CTkSwitch(self.barra_lateral,
                                             text="Modo Escuro")
        self.switch_mododark.pack(pady=(10,10),side="bottom") # Side é a orientação, que por padrão vem top

    def construirAbaPerfil(self):
        pass

    def construirAbaPreferencias(self):
        pass

    def construirAbaSistemas(self):
        pass

janela = Aplicativo()
janela.mainloop()
