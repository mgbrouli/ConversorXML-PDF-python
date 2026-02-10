import tkinter as tk
from tkinter import filedialog, messagebox
import os

from parser import parse_xml
from pdf_generator import generate_pdf



def selecionar_xml():
    global arquivos_xml

    arquivos_xml = filedialog.askopenfilenames(
        title="Selecionar arquivo XML",
        filetypes=[("Arquivos XML", "*.xml")]
    )
    if arquivos_xml:
        entrada_var.set(f"{len(arquivos_xml)} arquivos(s) selecionados(s)")


def converter():
    if not arquivos_xml:
        messagebox.showerror("Error", "Seleciona um arquivo XML valido")
        return
    
    os.makedirs("output", exist_ok=True)
    sucesso = 0
    erros = 0

    for xml_path in arquivos_xml:


        try:
            data = parse_xml(xml_path)

            
            nome_base = os.path.splitext(os.path.basename(xml_path))[0]
            saida_pdf = os.path.join("output", nome_base + ".pdf")

            generate_pdf(data, saida_pdf)
            sucesso += 1

            
        except Exception as e:
            print(f"Erro em {xml_path}: {e}")
            erros +=1

    messagebox.showinfo(
        "Finalizdo",
        f"Convertidos: {sucesso}\nErros: {erros}"
    )
            


#-------------------Janela--------------------------
janela = tk.Tk()
janela.title("Xml para PDF")
janela.geometry("420x180")
janela.resizable(False, False)

#-------------------Layout-------------------------

frame = tk.Frame(janela, padx=15, pady=15)
frame.pack(fill="both", expand=True)

tk.Label(frame, text="Arquivo XML: ").pack(anchor="w")

entrada_var = tk.StringVar()
entrada = tk.Entry(frame, textvariable=entrada_var)
entrada.pack(fill="x", pady=5)

tk.Button(frame, text="Selecionar XML",
          command=selecionar_xml).pack(pady=5)
tk.Button(frame, text="Converter para PDF",
          command=converter).pack(pady=10)

janela.mainloop()