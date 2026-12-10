import tkinter as tk
import diario_corrida as dc
import os 
import datetime


def mostrar_pace():
    texto_tempo_corrida = entrada_tempo.get()    # pega a entrada de tempo
    texto_distancia_corrida = entrada_distancia.get()  # pega a entrada de distancia
    texto_data = entrada_data.get() # pega a data
    try:
        tempo = dc.converter_decimal_positivo(texto_tempo_corrida)  # converte para valor valido
        distancia = dc.converter_decimal_positivo(texto_distancia_corrida) #converte para valor valido
        pace = dc.calcular_pace(distancia, tempo) # calcula o pace com valores validos usando a função calcular pace do diario
    except ValueError:
        resultado_pace.config(text="Informe um tempo e uma distância válidos")
    else:        
        try:
            data = datetime.datetime.strptime(texto_data, "%d/%m/%Y")
        except ValueError:
            resultado_pace.config(text="Informe uma data válida (DD/MM/AAAA).")
        else:
            resultado_pace.config(text=dc.formatar_pace(pace))    # adiciona o texto com resultado do pace calculado ao label antes vazio/ ou com valor anterior ou com aviso de valor inválido. 
            corrida = {
                "distancia_km" : distancia,
                "tempo_min" : tempo,
                "pace" : pace,
                "data": data.strftime("%Y-%m-%d"),
            }
            return corrida

def salvar_treino():
    corrida = mostrar_pace()
    if corrida is None:
        return
    copia_corridas = corridas.copy()
    copia_corridas.append(corrida)
    
    try:
        dc.salvar_corridas(copia_corridas, caminho_arquivo)
    except OSError:
        resultado_pace.config(text="Não foi possível salvar o treino.")
    else:
        corridas.append(corrida)
        if len(corridas) == 1:
            mensagem_corridas_vazia.destroy()
        lista_treinos.insert(tk.END, dc.formatar_corrida(corrida))
        linha_resumo_quantidade.config(text=f"Quantidade de corridas: {len(corridas)}")
        resumo = dc.calcular_resumo(corridas)
        linha_resumo_distancia.config(text=f"Distância total: {resumo['distancia_total']} km")
        linha_resumo_tempo.config(text=f"Tempo total: {resumo['tempo_total']} min")
        linha_resumo_pace.config(text=f"Pace médio: {dc.formatar_pace(resumo['pace_medio'])}")
        resultado_pace.config(text="Treino salvo.")
        

caminho_arquivo = os.path.join(os.path.dirname(__file__), "corridas.json")
corridas = dc.carregar_corridas(caminho_arquivo)

janela = tk.Tk()
janela.title("Diário de Corrida")
janela.geometry("600x400")
titulo = tk.Label(janela, text="Meus treinos")
titulo.pack()

quadro_treinos = tk.Frame(janela)
quadro_treinos.pack()

lista_treinos = tk.Listbox(quadro_treinos, height=4, width=60)
lista_treinos.pack(side="left")
barra_treinos = tk.Scrollbar(quadro_treinos, orient="vertical")
barra_treinos.pack(side="right", fill="y")
barra_treinos.config(command=lista_treinos.yview) # Barra → lista: ao arrastar a barra, yview muda quais linhas estão visíveis.
lista_treinos.config(yscrollcommand=barra_treinos.set) # Lista → barra: ao rolar com a rodinha do mouse, set atualiza a posição do indicador na barra.

if not corridas:
    mensagem_corridas_vazia = tk.Label(janela, text="Nenhuma corrida registrada.")
    mensagem_corridas_vazia.pack()
else:
    for corrida in corridas:
        texto_corrida = dc.formatar_corrida(corrida)
        lista_treinos.insert(tk.END, texto_corrida)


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


linha_tempo = tk.Label(janela, text="Tempo(min)") ## cria o label
linha_tempo.pack() # coloca na janela o label 
entrada_tempo = tk.Entry(janela) # cria o campo para digitar o tempo
entrada_tempo.pack() # coloca na janela o campo

linha_data = tk.Label(janela, text="Data do treino (DD/MM/AAAA)")
linha_data.pack()
entrada_data = tk.Entry(janela)
entrada_data.pack()

botao_ler_distancia_e_tempo = tk.Button(janela, text="Prévia do treino", command=mostrar_pace)
botao_ler_distancia_e_tempo.pack()

resultado_pace = tk.Label(janela, text="")
resultado_pace.pack()

botao_salvar_treino = tk.Button(janela, text="Salvar Treino", command=salvar_treino)
botao_salvar_treino.pack()





botao_sair = tk.Button(janela, text="Sair", command=janela.destroy)
botao_sair.pack(side="bottom")



janela.mainloop()