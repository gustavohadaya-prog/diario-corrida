import tkinter as tk
import diario_corrida as dc
import os 

caminho_arquivo = os.path.join(os.path.dirname(__file__), "corridas.json")
corridas = dc.carregar_corridas(caminho_arquivo)

janela = tk.Tk()
janela.title("Diário de Corrida")
janela.geometry("600x400")
titulo = tk.Label(janela, text="Meus treinos")
titulo.pack()

if not corridas:
    mensagem_corridas_vazia = tk.Label(janela, text="Nenhuma corrida registrada.")
    mensagem_corridas_vazia.pack()
else:
    for corrida in corridas:
        texto_corrida = dc.formatar_corrida(corrida)
        linha_corrida = tk.Label(janela, text=texto_corrida)
        linha_corrida.pack()


botao_sair = tk.Button(janela, text="Sair", command=janela.destroy)
botao_sair.pack(side="bottom")



janela.mainloop()