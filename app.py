import customtkinter as ctk
from CTkTable import CTkTable

from repositorio import listar_livros, buscar_livros, inserir_livro,excluir_livro,buscar_livros_genero

#comandops do sistema
def excluir_livro2(codigo_geral):
    excluir_livro(codigo_geral)
    atualizar_lista_livros()

def pesquisar_genero():
    genero = genero_menu_buscar.get()

    livros = buscar_livros_genero(genero)

    mostrar_livros(livros)

def pesquisar():
    termo = pesquisa_entry.get()

    livros = buscar_livros(termo)

    mostrar_livros(livros)

def mostrar_livros(livros):
    global tabela

    valores = [
        ["Código", "ISBN", "Título", "Gênero", "Editora", "Ano"]
    ]

    for livro in livros:
        valores.append(list(livro))

    # Apaga a tabela anterior
    if tabela is not None:
        tabela.destroy()

    # Cria a tabela atualizada
    tabela = CTkTable(
        master=scroll,
        row=len(valores),
        column=6,
        values=valores
    )

    tabela.pack(expand=True, fill="both", padx=5, pady=5)

    
def limpar_campos():
    isbn_entry.delete(0, "end")
    titulo_entry.delete(0, "end")
    genero_menu.set("")
    editora_entry.delete(0, "end")
    ano_entry.delete(0, "end")

tabela = None
def atualizar_lista_livros():
    livros = listar_livros()
    mostrar_livros(livros)

def inserir():
    isbn = isbn_entry.get()
    titulo = titulo_entry.get()
    genero = genero_menu.get()
    editora = editora_entry.get()
    ano = ano_entry.get()

    inserir_livro(isbn, titulo, genero, editora, ano)
    atualizar_lista_livros()

#interface do app
app = ctk.CTk()
app.geometry("800x800")
app.title("Biblioteca Enniuz Muniz")

ctk.CTkLabel(app, text="Biblioteca Enniuz Muniz", font=("Arial", 20)).place(x=30, y=10)
ctk.CTkFrame(app, width=800, height=3,fg_color="#414446").place(x=0, y=50)
ctk.CTkLabel(app, text="Sistema de Gestão de acervo", font=("Arial", 25)).place(x=205, y=65)
ctk.CTkFrame(app, width=800, height=3,fg_color="#414446").place(x=0, y=110)

ctk.CTkFrame(app, width=700, height=130,border_width=2,border_color="#414446",fg_color="transparent",bg_color="transparent").place(x=50, y=150)
ctk.CTkFrame(app, width=170, height=40,border_width=2,border_color="#414446",fg_color="transparent",bg_color="transparent").place(x=30, y=140)
ctk.CTkLabel(app, text="Cadastro de livros", font=("Arial", 20),fg_color="transparent",bg_color="transparent").place(x=35, y=145)
ctk.CTkLabel(app, text="ISBN:", font=("Arial", 20),fg_color="transparent",bg_color="transparent").place(x=70, y=180)
ctk.CTkLabel(app, text="Título:", font=("Arial", 20),fg_color="transparent",bg_color="transparent").place(x=70, y=210)
ctk.CTkLabel(app, text="Gênero:", font=("Arial", 20),fg_color="transparent",bg_color="transparent").place(x=70, y=240)
ctk.CTkLabel(app, text="Editora:", font=("Arial", 20),fg_color="transparent",bg_color="transparent").place(x=400, y=180)
ctk.CTkLabel(app, text="Ano de publicação:", font=("Arial", 20),fg_color="transparent",bg_color="transparent").place(x=400, y=210)

ctk.CTkFrame(app, width=700, height=70,border_width=2,border_color="#414446",fg_color="transparent",bg_color="transparent").place(x=50, y=320)
ctk.CTkFrame(app, width=160, height=40,border_width=2,border_color="#414446",fg_color="transparent",bg_color="transparent").place(x=30, y=300)
ctk.CTkLabel(app, text="Pesquisar livros", font=("Arial", 20),fg_color="transparent",bg_color="transparent").place(x=40, y=305)

ctk.CTkFrame(app, width=700, height=260,border_width=2,border_color="#414446",fg_color="transparent",bg_color="transparent").place(x=50, y=420)
scroll = ctk.CTkScrollableFrame(app, width=640, height=10)
scroll.place(x=70, y=440)
ctk.CTkFrame(app, width=160, height=40,border_width=2,border_color="#414446",fg_color="transparent",bg_color="transparent").place(x=30, y=400)
ctk.CTkLabel(app, text="Acervo de livros", font=("Arial", 20),fg_color="transparent",bg_color="transparent").place(x=40, y=405)

#tabela de livros  
valores = [
    ["ISBN", "Título", "Gênero", "Editora", "Ano de publicação"]
]

tabela = CTkTable(master=scroll, row=len(valores), column=6, values=valores)
tabela.pack(expand=True, fill="both")

#area de pesquisa
pesquisa_entry = ctk.CTkEntry(app, width=300)
pesquisa_entry.insert(0, "Digite o título do livro")
pesquisa_entry.bind("<FocusIn>", lambda event: pesquisa_entry.delete(0, "end"))
pesquisa_entry.place(x=70, y=350)

#botao de pesquisa
pesquisa_button = ctk.CTkButton(app, text="Pesquisar", width=100,fg_color="#0D4D00", command=pesquisar)
pesquisa_button.place(x=380, y=350)
listar_tudos_button = ctk.CTkButton(app, text="Listar todos", width=100, command=atualizar_lista_livros)
listar_tudos_button.place(x=500, y=350)


#entrys para inserir valores
isbn_entry = ctk.CTkEntry(app, width=200)
isbn_entry.place(x=150, y=180)
titulo_entry = ctk.CTkEntry(app, width=200)
titulo_entry.place(x=150, y=210)
editora_entry = ctk.CTkEntry(app, width=170)
editora_entry.place(x=570, y=180)
ano_entry = ctk.CTkEntry(app, width=170)
ano_entry.place(x=570, y=210)
# option meno de generos
genero_menu = ctk.CTkOptionMenu(
    app,
    values=[
        "Romance",
        "Fantasia",
        "Suspense",
        "Terror",
        "Aventura",
        "Ficção científica",
        "Drama",
        "Biografia"
    ],
    width=180,fg_color="#414446"
)
genero_menu.place(x=160, y=240)
botao_salvar = ctk.CTkButton(app, text="Salvar", width=100,fg_color="#2E8B57", command=inserir)
botao_salvar.place(x=350, y=240)
botao_limpar = ctk.CTkButton(app, text="Limpar", width=100,fg_color="#B86018", command=limpar_campos )
botao_limpar.place(x=470, y=240)
ctk.CTkFrame(app, width=345, height=50,border_width=2,border_color="#414446",fg_color="transparent",bg_color="transparent").place(x=405, y=720)
genero_menu_buscar = ctk.CTkOptionMenu(
    app,
    values=[
        "Romance",
        "Fantasia",
        "Suspense",
        "Terror",
        "Aventura",
        "Ficção científica",
        "Drama",
        "Biografia"
    ],
    width=200,fg_color="#414446"
)
genero_menu_buscar.place(x=450, y=730)
buscar_genero_button = ctk.CTkButton(app, text="Buscar", width=50,fg_color="#0D4D00", command=pesquisar_genero)
buscar_genero_button.place(x=670, y=730)

#exclusao de livros
ctk.CTkFrame(app, width=345, height=50,border_width=2,border_color="#414446",fg_color="transparent",bg_color="transparent").place(x=50, y=720)
ctk.CTkFrame(app, width=170, height=40,border_width=2,border_color="#414446",fg_color="transparent",bg_color="transparent").place(x=30, y=700)
ctk.CTkLabel(app, text="Excluir livro pelo código", font=("Arial", 15),fg_color="transparent",bg_color="transparent").place(x=38, y=706)
codigo_excluir_entry = ctk.CTkEntry(app, width=200)
codigo_excluir_entry.insert(0, "Digite o código do livro")
codigo_excluir_entry.bind("<FocusIn>", lambda event: codigo_excluir_entry.delete(0, "end"))
codigo_excluir_entry.place(x=70, y=730)
excluir_button = ctk.CTkButton(app, text="Excluir", width=100,fg_color="#E74856", command=lambda: excluir_livro2(codigo_excluir_entry.get()))
excluir_button.place(x=280, y=730)



atualizar_lista_livros()
app.mainloop()  
