import tkinter as tk
import diario_corrida as dc


corrida_exemplo = {
    "distancia_km": 5.0,
    "tempo_min": 30.0,
    "pace": 6.0,
    "data": "2026-12-01",
}

texto_corrida = dc.formatar_corrida(corrida_exemplo)

janela = tk.Tk()
janela.title("Diário de Corrida")
janela.geometry("600x400")
titulo = tk.Label(janela, text="Meus treinos")
titulo.pack()

linha_corrida = tk.Label(janela, text=texto_corrida)
linha_corrida.pack()



botao_sair = tk.Button(janela, text="Sair", command=janela.destroy)
botao_sair.pack(side="bottom")



janela.mainloop()