# TESTE DE INTERFACE SIMPLES COM CUSTOMTKINTER
# Essa janela será dividida em duas partes, uma janela lateral na esquerda com opções "gerais", como modo escuro e afins,
# E a janela do lado direito, que terá as 3 abas com recursos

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

        # Adicionar as 3 abas da janela de abas
        self.janela_abas.add("Perfil")
        self.janela_abas.add("Preferências")
        self.janela_abas.add("Dashboard")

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
        self.switch_mododark.select() # Por padrão o modo escuro

    # Agora vamos construir as 3 abas do menu da direita, que já criamos lá em cima no janela_abas
    def construirAbaPerfil(self):
        self.aba_perfil = self.janela_abas.tab("Perfil")
        # campo de nome
        self.campo_nome = ctk.CTkEntry(self.aba_perfil,
                                  placeholder_text="Digite o seu nome",
                                  width=300)
        self.campo_nome.pack(pady=(20,20))
        
        # Nivel de usuario (Radio button)
        self.nivel_usuario = ctk.IntVar(value=0) # Usamos uma IntVar para registrar as respostas
        self.radio_label = ctk.CTkLabel(self.aba_perfil,text="Nível do Usuário")
        # Os botões abaixo vão editar a variavel nivel_usuario
        self.radio_basico = ctk.CTkRadioButton(self.aba_perfil,text="Básico",variable=self.nivel_usuario,value=1)
        self.radio_admin = ctk.CTkRadioButton(self.aba_perfil,text="Admin",variable=self.nivel_usuario,value=2)

        self.radio_label.pack()
        self.radio_basico.pack()
        self.radio_admin.pack()

        # Checkbox de notificações
        self.checkbox_notificacoes = ctk.CTkCheckBox(self.aba_perfil,
                                                     text="Receber notificações por email")
        self.checkbox_notificacoes.pack(pady=(20,20))

        # Botão salvar perfil
        self.botao_salvar_perfil = ctk.CTkButton(self.aba_perfil,text="Salvar perfil",fg_color="green",hover_color="darkgreen")

        self.botao_salvar_perfil.pack(pady=(20,20))

    def construirAbaPreferencias(self):
        self.aba_preferencias = self.janela_abas.tab("Preferências")

        # label
        self.label_idiomas = ctk.CTkLabel(self.aba_preferencias,text="Selecione o idioma:")
        self.label_idiomas.pack(pady=(20,5))

        # Menu idiomas
        self.menu_idiomas = ctk.CTkOptionMenu(self.aba_preferencias,values=["Português","Inglês","Espanhol"])
        self.menu_idiomas.pack(pady=(0,20))

        # Label
        self.label_volume = ctk.CTkLabel(self.aba_preferencias,text="Volume do Sistema:")
        self.label_volume.pack(pady=(0,5))

        # Slider
        self.slider_volume = ctk.CTkSlider(self.aba_preferencias,from_=0,to=100)
        self.slider_volume.set(50)
        self.slider_volume.pack()

        # Label de porcentagem de volume
        self.label_valor_volume = ctk.CTkLabel(self.aba_preferencias,text="50%")
        self.label_valor_volume.pack()
        
    def construirAbaSistemas(self):
        self.aba_sistema = self.janela_abas.tab("Dashboard")

        # Label
        self.label_carregamento = ctk.CTkLabel(self.aba_sistema,text="Testar Carregamento do Sistema",font=ctk.CTkFont(size=18,weight="bold"))
        self.label_carregamento.pack(pady=(30,30))

        # Barra
        self.barra_progresso = ctk.CTkProgressBar(self.aba_sistema,width=400)
        self.barra_progresso.pack(pady=(10,10))
        self.barra_progresso.set(0)

        # Botao embaixo
        self.botao_progresso = ctk.CTkButton(self.aba_sistema,text="Iniciar Carregamento")
        self.botao_progresso.pack(pady=(20,20))

janela = Aplicativo()
janela.mainloop()
