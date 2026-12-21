import tkinter as tk
import diario_corrida as dc
import os
import datetime
import json
from tkinter import messagebox
from tkinter import ttk

meses = [
    "Janeiro",
    "Fevereiro",
    "Março",
    "Abril",
    "Maio",
    "Junho",
    "Julho",
    "Agosto",
    "Setembro",
    "Outubro",
    "Novembro",
    "Dezembro",
]

def mostrar_pace():
    texto_tempo_corrida = entrada_tempo.get()
    texto_distancia_corrida = entrada_distancia.get()
    texto_data = entrada_data.get()
    try:
        tempo = dc.converter_decimal_positivo(texto_tempo_corrida)
        distancia = dc.converter_decimal_positivo(texto_distancia_corrida)
        pace = dc.calcular_pace(distancia, tempo)
    except ValueError:
        mensagem_status.config(text="Informe um tempo e uma distância válidos")
    else:
        try:
            data = datetime.datetime.strptime(texto_data, "%d/%m/%Y")
        except ValueError:
            mensagem_status.config(text="Informe uma data válida (DD/MM/AAAA).")
        else:
            mensagem_status.config(text=dc.formatar_pace(pace))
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
    if indice_em_edicao is not None:
        copia_corridas[indice_em_edicao] = corrida
    else:
        copia_corridas.append(corrida)
    try:
        dc.salvar_corridas(copia_corridas, caminho_arquivo)
    except OSError:
        mensagem_status.config(text="Não foi possível salvar o treino.")
    else:
        if indice_em_edicao is not None:
            corridas[indice_em_edicao] = corrida
        else:
            corridas.append(corrida)
        encerrar_edicao()
        atualizar_lista_treinos()
        mostrar_resumo_geral()
        mensagem_status.config(text="Treino salvo.")


def atualizar_resumo(resumo):
    linha_resumo_quantidade.config(text=f"Quantidade de corridas: {resumo['numero_corridas']}")
    linha_resumo_distancia.config(text=f"Distância total: {resumo['distancia_total']} km")
    linha_resumo_tempo.config(text=f"Tempo total: {resumo['tempo_total']} min")
    pace_medio = resumo["pace_medio"]
    if pace_medio is None:
        resumo_txt_pace = "Pace médio: sem dados"
    else:
        resumo_txt_pace = f"Pace médio: {dc.formatar_pace(pace_medio)}"
    linha_resumo_pace.config(text=resumo_txt_pace)


def excluir_treino():
    global corridas
    if indice_em_edicao is not None:
        messagebox.showwarning("Edição em andamento", "Salve ou cancele a edição antes de excluir um treino.")
        return
    selecao = lista_treinos.curselection()
    if not selecao:
        mensagem_status.config(text="Selecione um treino para excluir")
        return
    indice_exclusao = selecao[0]
    texto_corrida = dc.formatar_corrida(corridas[indice_exclusao])
    resposta = messagebox.askyesno("Excluir treino", f"Esta corrida será apagada: \n\n {texto_corrida} \n Deseja continuar?")
    if resposta:
        corridas_atualizadas = corridas.copy()
        corridas_atualizadas.pop(indice_exclusao)
        try:
            dc.salvar_corridas(corridas_atualizadas, caminho_arquivo)
        except OSError:
            messagebox.showerror("Erro", "Não foi possível excluir o treino")
        else:
            corridas = corridas_atualizadas
            atualizar_lista_treinos()
            mostrar_resumo_geral()
            mensagem_status.config(text="Corrida excluída")


def limpar_campos():
    entrada_distancia.delete(0, tk.END)
    entrada_tempo.delete(0, tk.END)
    entrada_data.delete(0, tk.END)


def iniciar_edicao():
    global indice_em_edicao
    if indice_em_edicao is not None:
        mensagem_status.config(text="Existe uma edição em andamento. Salve ou cancele primeiro.")
        return
    selecao = lista_treinos.curselection()
    if not selecao:
        mensagem_status.config(text="Selecione um treino para editar")
        return
    indice_em_edicao = selecao[0]
    treino = corridas[indice_em_edicao]
    mensagem_edicao.config(text=f"Editando corrida: {dc.formatar_corrida(treino)}")
    mensagem_status.config(text="")

    entrada_distancia.delete(0, tk.END)
    entrada_distancia.insert(0, str(treino["distancia_km"]))
    entrada_tempo.delete(0, tk.END)
    entrada_tempo.insert(0, str(treino["tempo_min"]))
    entrada_data.delete(0, tk.END)

    if "data" in treino:
        data = datetime.datetime.strptime(treino["data"], "%Y-%m-%d")
        data_formatada = data.strftime("%d/%m/%Y")
        entrada_data.insert(0, data_formatada)


def atualizar_lista_treinos():
    if not corridas:
        mensagem_corridas_vazia.pack()
    else:
        mensagem_corridas_vazia.pack_forget()
    lista_treinos.delete(0, tk.END)
    for corrida in corridas:
        texto_corrida = dc.formatar_corrida(corrida)
        lista_treinos.insert(tk.END, texto_corrida)


def encerrar_edicao():
    global indice_em_edicao
    indice_em_edicao = None
    limpar_campos()
    lista_treinos.selection_clear(0, tk.END)
    mensagem_edicao.config(text="")
    mensagem_status.config(text="")


def consultar_resumo_mensal():
    texto_mes = seletor_mes.get()
    if not texto_mes:
        mensagem_status.config(text="Selecione um mês.")
        return
    texto_ano = seletor_ano.get()
    if not texto_ano:
        mensagem_status.config(text="Selecione um ano.")
        return
    mensagem_status.config(text="")
    mes = seletor_mes.current() + 1
    ano = int(texto_ano)
    atualizar_resumo(dc.calcular_resumo_mensal(corridas, ano, mes))


def mostrar_resumo_geral():
    atualizar_resumo(dc.calcular_resumo(corridas))
    seletor_ano.set("")
    seletor_mes.set("")
    seletor_ano.config(values=dc.obter_anos_disponiveis(corridas))
    mensagem_status.config(text="")


janela = tk.Tk()
janela.title("Diário de Corrida")
janela.minsize(600, 480)

try:
    pasta_dados = dc.obter_pasta_dados()
    caminho_arquivo = os.path.join(pasta_dados, "corridas.json")
    corridas = dc.carregar_corridas(caminho_arquivo)
except json.JSONDecodeError:
    messagebox.showerror("Erro", "Não foi possível carregar as corridas. O arquivo contém um JSON inválido e o programa será encerrado.", parent=janela)
    janela.destroy()
    raise SystemExit(1)
except ValueError as erro:
    messagebox.showerror("Erro", str(erro), parent=janela)
    janela.destroy()
    raise SystemExit(1)
except OSError:
    messagebox.showerror("Erro", "Não foi possível acessar os dados do programa.", parent=janela)
    janela.destroy()
    raise SystemExit(1)


indice_em_edicao = None # cria a variavel para armazenar o indice da corrida que sera editada #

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

frame_botoes = tk.Frame(janela)
frame_botoes.pack()

botao_editar_treino = tk.Button(frame_botoes, text="Editar treino", command=iniciar_edicao)
botao_editar_treino.pack(side="left")
botao_excluir_treino = tk.Button(frame_botoes, text="Excluir treino", command=excluir_treino)
botao_excluir_treino.pack(side="right")
botao_cancelar_edicao = tk.Button(frame_botoes, text="Cancelar edição", command=encerrar_edicao)
botao_cancelar_edicao.pack(side="right")


mensagem_corridas_vazia = tk.Label(janela, text="Nenhuma corrida registrada.")
atualizar_lista_treinos()


resumo = dc.calcular_resumo(corridas)
titulo_resumo = tk.Label(janela, text="Resumo das corridas")
titulo_resumo.pack()

frame_seletores = tk.Frame(janela)
frame_seletores.pack()
seletor_mes = ttk.Combobox(frame_seletores, values=meses, state="readonly")
seletor_mes.pack(side="left")
seletor_ano = ttk.Combobox(frame_seletores, values=dc.obter_anos_disponiveis(corridas), state="readonly")
seletor_ano.pack(side="left")
botao_consultar_resumo = tk.Button(frame_seletores, text="Consultar resumo", command=consultar_resumo_mensal)
botao_consultar_resumo.pack(side="left")
botao_consultar_resumo_geral = tk.Button(frame_seletores, text="Consultar resumo geral", command=mostrar_resumo_geral)
botao_consultar_resumo_geral.pack(side="left")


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

mensagem_edicao = tk.Label(janela, text="")
mensagem_edicao.pack()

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

mensagem_status = tk.Label(janela, text="")
mensagem_status.pack()

botao_salvar_treino = tk.Button(janela, text="Salvar Treino", command=salvar_treino)
botao_salvar_treino.pack()





botao_sair = tk.Button(janela, text="Sair", command=janela.destroy)
botao_sair.pack(side="bottom")



janela.mainloop()