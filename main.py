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
            text="Título da Tarefa",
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

        # criação de um rotulo(label) para o campo descrição
        label_description = tk.Label(
            input_frame,
            text="Descrição da Tarefa",
            font=("Arial", 12),
            bg="#f0f0f0",
        )

        # posiciona o rotulo no quadro de entrada
        label_description.grid(
            row=1,
            column=0,
            sticky="ne",
            pady=5,
            padx=5,
        )

        # criação de um widgwt de texto para entrada da descrição da tarefa
        self.text_description = tk.Text(
            input_frame, width=55, height=5, font=("Arial", 11)
        )

        # posiciona o widget de texto no grid do quadro de entrada
        self.text_description.grid(
            row=1,
            column=1,
            columnspan=3,
            sticky="w",
            pady=5,
            padx=5,
        )

        # criação de um rotulo para o compo "Status da Tarefa"
        label_status = tk.Label(
            input_frame,
            text="Status da Tarefa",
            font=("Arial", 12),
            bg="#f0f0f0",
        )

        # posiciona o rotulo no quadro de entrada
        label_status.grid(
            row=2,
            column=0,
            sticky="we",
            pady=5,
            padx=5,
        )

        # criação de uma variável que irá armazenar o valor de status escolhido
        # pelo usuário
        self.status = tk.StringVar()

        # criação de um comboBox para permitir ao usuario selecioner um status
        self.combo_status = ttk.Combobox(
            input_frame,
            textvariable=self.status,
            values=["Pendente", "Concluída"],  # opções para seleção
            state="readonly",  # somente leitura
            font=("Arial", 11),
        )

        # posiciona o comboBox
        self.combo_status.grid(row=2, column=1, sticky="w", pady=8, padx=5)

        # define o indice inicial da lista. O primeiro item da lista ficará
        # visível
        self.combo_status.current(0)

        # criação de um quadro que irá conter os botões de ações principais
        button_frame = tk.Frame(self.window, bg="#f0f0f0")

        # empacota o quadro de botões na janela principal
        button_frame.pack(pady=10)

        # cria o botão "adicionar tarefa" no quadro de botões
        button_add = tk.Button(
            button_frame,
            text="Adicionar Tarefa",
            command=self.add_task,  # função a ser executada ao clicar no botão
            bg="#a5d6a7",
            font=("Arial", 11, "bold"),
            width=18,
        )

        # posiciona o botão "adicionar tarefa" dentro do quadro
        button_add.grid(row=0, column=0, padx=10, pady=5)

        # cria o botão "atualizar tarefa"
        button_refresh = tk.Button(
            button_frame,
            text="Atualizar Tarefa",
            command=self.refresh_task,  # função a ser executada
            bg="#fff59d",
            font=("Arial", 11, "bold"),
            width=18,
        )

        # posiciona o botão
        button_refresh.grid(row=0, column=1, padx=10, pady=5)

        # criação do botão de deletar tarefa
        button_delete = tk.Button(
            button_frame,
            text="Excluir Tarefa",
            command=self.delete_task,  # função a ser executada
            bg="#ef9a9a",
            font=("Arial", 11, "bold"),
            width=18,
        )

        # posiciona o botão
        button_delete.grid(row=0, column=2, padx=10, pady=5)

        # criação de quadro para agrupar os elementos do filtro de status
        filter_frame = tk.Frame(self.window, bg="#f0f0f0")

        # posicionan o quadro filtro na janela principal
        filter_frame.pack(pady=10)

        # criação de um rotulo para o quadro de filtragem
        label_filter = tk.Label(
            filter_frame,
            text="Filtrar por Status",
            font=("Arial", 12),
            bg="#f0f0f0",
        )

        # posiciona o rotulo dentro do quadro
        label_filter.grid(row=0, column=0, padx=5)

        # criação de uma variavel para armazenar e gerenciar o status
        # selecionado
        self.filter = tk.StringVar()

        # criação do comboBox para filtrar as tarefas por status
        self.combo_filter = ttk.Combobox(
            filter_frame,
            textvariable=self.filter,
            values=["Todos", "Pendente", "Concluido"],
            state="readonly",
            font=("Arial", 11),
        )

        # seleciona o primeiro item da lista para aparecer na lista
        self.combo_filter.current(0)

        # posiciona o comboBox
        self.combo_filter.grid(row=0, column=1, padx=5)

        # criação do botão de aplicar o filtro
        button_filter = tk.Button(
            filter_frame,
            text="Aplicar Filtro",
            command=self.apply_filter,  # função a ser executada ao selecionar
            bg="#81d4fa",
            font=("Arial", 11, "bold"),
            width=15,
        )

        # posiciona o botão de filtrar
        button_filter.grid(row=0, column=2, padx=5)

        tree_frame = tk.Frame(self.window, bg="#f0f0f0")

        tree_frame.pack(pady=20, fill="both", expand=True)

        scroll_bar = tk.Scrollbar(tree_frame, orient="vertical")

        scroll_bar.pack(side=tk.RIGHT, fill=tk.Y)

        self.task_tree = ttk.Treeview(
            tree_frame,
            columns=("Título", "Descrição", "Status"),
            show=("headings"),
            height=15,
            yscrollcommand=scroll_bar.set,
        )

        self.task_tree.heading("Título", text="Título")

        self.task_tree.heading("Descrição", text="Descrição")

        self.task_tree.heading("Status", text="Status")

        self.task_tree.column("Título", width=220)

        self.task_tree.column("Descrição", width=480)

        self.task_tree.column("Status", width=120)

        self.task_tree.bind("<<TreeviewSelect>>", self.click_task_tree)

        self.task_tree.pack(
            pady=10,
            padx=10,
            fill="both",
            expand=True,
        )

        scroll_bar.config(command=self.task_tree.yview)

        self.task_tree = None

        self.load_task()

    def add_task(self):
        print("Adicionado")

    def refresh_task(self):
        print("Atualizado")

    def delete_task(self):
        print("deletado")

    def apply_filter(self):
        print("Filtro aplicado")

    def click_task_tree(self, event):
        print("Clicar em tarefas")

    def load_task(self, filter_status=None):
        print("filtrando status")


# cria a janela principal da aplicação
main_window = tk.Tk()

# cria uma instancia da classe criada.
# a janela principal criada acima é passada como argumento para o construtor
# da classe. Isso permite que a interface grafica definida na classe seja
# exibida na janela principal
app = TaskManagerApp(main_window)

# inicia o loop principal da interface grafica
main_window.mainloop()

# parou em 47:00
