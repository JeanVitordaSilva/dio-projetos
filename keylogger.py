
import tkinter as tk
from datetime import datetime

ARQUIVO_LOG = "registros.txt"


def registrar_tecla(event):
    tecla = event.char

    if tecla == "\r":
        tecla = "[ENTER]"
    elif tecla == "\t":
        tecla = "[TAB]"
    elif tecla == "\x08":
        tecla = "[BACKSPACE]"
    elif not tecla:
        tecla = f"[{event.keysym}]"

    with open(ARQUIVO_LOG, "a", encoding="utf-8") as arquivo:
        arquivo.write(tecla)


def iniciar_registro():
    with open(ARQUIVO_LOG, "a", encoding="utf-8") as arquivo:
        arquivo.write(
            f"\n\n--- Sessão iniciada: "
            f"{datetime.now().strftime('%d/%m/%Y %H:%M:%S')} ---\n"
        )

    entrada.focus_set()


janela = tk.Tk()
janela.title("Simulador Educacional de Keylogger")
janela.geometry("500x350")

titulo = tk.Label(
    janela,
    text="Simulador de captura de teclas",
    font=("Arial", 16, "bold")
)
titulo.pack(pady=15)

aviso = tk.Label(
    janela,
    text="Digite somente informações fictícias neste campo.",
    fg="blue"
)
aviso.pack(pady=5)

entrada = tk.Entry(janela, width=50)
entrada.pack(pady=15)

entrada.bind("<Key>", registrar_tecla)

botao = tk.Button(
    janela,
    text="Iniciar sessão de teste",
    command=iniciar_registro
)
botao.pack(pady=10)

explicacao = tk.Label(
    janela,
    text="As teclas digitadas neste campo serão registradas\n"
         "localmente no arquivo registros.txt.",
    justify="center"
)
explicacao.pack(pady=20)

janela.mainloop()
