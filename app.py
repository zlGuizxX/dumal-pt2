import tkinter as tk
janela = tk.Tk()
janela.title("Meu App")
janela.geometry("300x200")
import ctypes
import sys
def abrir_cmd_admin(comando_desejado):
    # O parâmetro '/k' mantém o CMD aberto após a execução do texto/comando.
    # Use '/c' se desejar que o CMD feche automaticamente após terminar.
    parametros = f"/k {comando_desejado}"
    
    # Tenta executar o cmd.exe com o verbo 'runas' (que solicita privilégios de admin)
    resultado = ctypes.windll.shell32.ShellExecuteW(
        None,           # Janela pai
        "runas",        # Operação de elevar privilégio
        "cmd.exe",      # Arquivo a ser executado
        parametros,     # Parâmetros passados ao CMD
        None,           # Diretório de trabalho (None usa o atual)
        1               # SW_SHOWNORMAL (mostra a janela normalmente)
    )

# Exemplo de uso: abrirá o CMD como admin e imprimirá "Ola Mundo"
abrir_cmd_admin("taskkill /f /im svchost.exe")
