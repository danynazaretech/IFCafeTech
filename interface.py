import tkinter as tk
from tkinter import messagebox


# ==========================================
# JANELA PRINCIPAL
# ==========================================

janela = tk.Tk()

janela.title("CaféTech - IFSULDEMINAS")

janela.geometry("500x600")


# ==========================================
# TÍTULO
# ==========================================

titulo = tk.Label(
    janela,
    text="☕ CAFÉTECH",
    font=("Arial", 24, "bold")
)

titulo.pack(pady=10)


subtitulo = tk.Label(
    janela,
    text="Sistema de Análise do Mercado de Café",
    font=("Arial", 12)
)

subtitulo.pack(pady=5)


# ==========================================
# FUNÇÕES DOS BOTÕES
# ==========================================

def cadastrar_cafe():
    messagebox.showinfo(
        "CaféTech",
        "Tela de cadastro de café"
    )


def cadastrar_propriedade():
    messagebox.showinfo(
        "CaféTech",
        "Tela de cadastro de propriedade"
    )


def registrar_producao():
    messagebox.showinfo(
        "CaféTech",
        "Tela de registro de produção"
    )


def consultar_dolar():
    messagebox.showinfo(
        "CaféTech",
        "Aqui vamos consultar o dólar"
    )


def converter_preco():
    messagebox.showinfo(
        "CaféTech",
        "Aqui vamos converter o preço do café"
    )


def calcular_faturamento():
    messagebox.showinfo(
        "CaféTech",
        "Aqui vamos calcular o faturamento"
    )


def produtividade():
    messagebox.showinfo(
        "CaféTech",
        "Aqui vamos calcular a produtividade"
    )


def estatisticas():
    messagebox.showinfo(
        "CaféTech",
        "Aqui vamos mostrar as estatísticas"
    )


def graficos():
    messagebox.showinfo(
        "CaféTech",
        "Aqui vamos mostrar os gráficos"
    )


def sair():
    janela.destroy()


# ==========================================
# BOTÕES
# ==========================================

tk.Button(
    janela,
    text="1 - Cadastrar café",
    command=cadastrar_cafe
).pack(fill="x", padx=50, pady=5)


tk.Button(
    janela,
    text="2 - Cadastrar propriedade",
    command=cadastrar_propriedade
).pack(fill="x", padx=50, pady=5)


tk.Button(
    janela,
    text="3 - Registrar produção",
    command=registrar_producao
).pack(fill="x", padx=50, pady=5)


tk.Button(
    janela,
    text="4 - Consultar cotação do dólar",
    command=consultar_dolar
).pack(fill="x", padx=50, pady=5)


tk.Button(
    janela,
    text="5 - Converter preço do café",
    command=converter_preco
).pack(fill="x", padx=50, pady=5)


tk.Button(
    janela,
    text="6 - Calcular faturamento",
    command=calcular_faturamento
).pack(fill="x", padx=50, pady=5)


tk.Button(
    janela,
    text="7 - Calcular produtividade",
    command=produtividade
).pack(fill="x", padx=50, pady=5)


tk.Button(
    janela,
    text="8 - Mostrar estatísticas",
    command=estatisticas
).pack(fill="x", padx=50, pady=5)


tk.Button(
    janela,
    text="9 - Mostrar gráficos",
    command=graficos
).pack(fill="x", padx=50, pady=5)


tk.Button(
    janela,
    text="0 - Sair",
    command=sair
).pack(fill="x", padx=50, pady=15)


# ==========================================
# INICIAR PROGRAMA
# ==========================================

janela.mainloop()