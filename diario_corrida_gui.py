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


resumo = dc.calcular_resumo(corridas)
titulo_resumo = tk.Label(janela, text="Resumo das corridas")
titulo_resumo.pack()

resumo_txt_quantidade= f"Quantidade de corridas: {resumo['numero_corridas']}"
linha_resumo_quantidade = tk.Label(janela, text=resumo_txt_quantidade)
linha_resumo_quantidade.pack()

resumo_txt_distancia= f"Distância total: {resumo['distancia_total']} km" 
linha_resumo_distancia = tk.Label(janela, text=resumo_txt_distancia)
linha_resumo_distancia.pack()

resumo_txt_tempo= f"Tempo total: {resumo['tempo_total']} min"
linha_resumo_tempo = tk.Label(janela, text=resumo_txt_tempo)
linha_resumo_tempo.pack()   

pace_medio = resumo["pace_medio"]
if pace_medio is None:
    resumo_txt_pace = "Pace médio: sem dados"
else:
    resumo_txt_pace = f"Pace médio: {dc.formatar_pace(pace_medio)}"

linha_resumo_pace = tk.Label(janela, text=resumo_txt_pace)
linha_resumo_pace.pack()


linha_entrada_distancia = tk.Label(janela, text="Distância percorrida (km): ")
linha_entrada_distancia.pack()
entrada_distancia = tk.Entry(janela)
entrada_distancia.pack()

def ler_distancia():
    texto_distancia = entrada_distancia.get()
    distancia = float(texto_distancia)

    print(distancia, type(distancia))

    

botao_ler = tk.Button(janela,text="Ler distancia", command=ler_distancia)
botao_ler.pack()



botao_sair = tk.Button(janela, text="Sair", command=janela.destroy)
botao_sair.pack(side="bottom")



janela.mainloop()