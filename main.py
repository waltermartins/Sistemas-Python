import tkinter as tk

# ttk é um conjunto de widgets que oferece uma aparencia moderna e temática
# messagebox é um módulo utilizado para abrir janelas de menssagem
from tkinter import ttk  # messagebox

from pymongo import MongoClient  # usado para estabelecer conexão com BD

# ObjectId é um identificador unico utilizado para referenciar docs especificos
# from bson.objectid import ObjectId


# define a classe que será responsável pela lógica e interface do aplicativo
class TaskManagerApp:
    def __init__(self, window):

        self.window = window

        # define o titulo da janela principal
        self.window.title("Gerenciador de tarefas")

        # configura as dimensões da jenela
        self.window.geometry("950x700")

        # define a cor de fundo da janela
        self.window.configure(bg="#f0f0f0")

        # cria uma instancia de Mongoclient para conexão com servidor mongoDB
        self.client = MongoClient("mongodb://localhost:27017/")

        # acessa o banco de dados "gerenciador_tarefas_bd."
        # se não existir, será criado ao inserir os primeiros dados
        self.bd = self.client["gerenciador_tarefas_bd"]

        # acessa a coleção(tabela) "tarefas" dentro do banco de dados
        self.colecao = self.bd["Tarefas"]

        # cria uma instância de Style para do modulo ttk para customizações
        window_style = ttk.Style()

        # define o tema de estilo
        window_style.theme_use("default")

        # configura o estilo para o widgets Treeview
        window_style.configure(
            "Treeview",
            background="#ffffff",
            foreground="black",
            rowheight=25,
            fielbackground="#ffffff",
            font=("Arial", 11),
        )

        # configura o estilo para o cabeçalho das colunas
        window_style.configure("Treeview.Heading", font=("Arial", 12, "bold"))

        # configurações adicionais para o Treeview ao selecionar uma linha
        window_style.map(
            "Treeview",
            background=[("selected", "black")],
            foreground=[("selected", "white")],
        )

        # criação de um quadro para o campo de entrada de dados no aplicativo
        input_frame = tk.Frame(self.window, bg="#f0f0f0")

        # empacota o quadro dentro da janela principal adicionando estilos
        input_frame.pack(pady=10, padx=10, fill="x")

        # criação de um rotulo para o campo de entrada criado
        label_title = tk.Label(
            input_frame,
            text="Titulo da Tarefa",
            font=("Arial, 12"),
            bg="#f0f0f0",
        )

        # posiciona o rotulo no quadro de entrada
        label_title.grid(row=0, column=0, sticky="e", padx=5, pady=5)

        # criação do campo de entradas (input)
        self.input_title = tk.Entry(input_frame, width=55, font=("Arial", 11))

        # posiciona o campo de entradas no quadro
        self.input_title.grid(
            row=0,
            column=1,
            columnspan=3,
            sticky="w",
            padx=5,
            pady=5,
        )


# cria a janela principal da aplicação
main_window = tk.Tk()

# cria uma instancia da classe criada.
# a janela principal criada acima é passada como argumento para o construtor
# da classe. Isso permite que a interface grafica definida na classe seja
# exibida na janela principal
app = TaskManagerApp(main_window)

# inicia o loop principal da interface grafica
main_window.mainloop()

# parou em 27:00
