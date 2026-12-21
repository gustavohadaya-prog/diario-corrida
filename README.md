# Diário de Corrida

Programa em Python para registrar treinos de corrida, acompanhar os
resultados e consultar o histórico. Pode ser utilizado pelo terminal
ou por meio de uma interface gráfica.

Projeto desenvolvido durante meus estudos de programação e
fundamentos de computação.

## Funcionalidades

### Funcionalidades comuns

- Registrar corridas com distância, tempo e data.
- Calcular o pace de cada corrida em minutos por quilômetro.
- Consultar o histórico de corridas.
- Visualizar o resumo geral com quantidade de corridas, distância total,
  tempo total e pace médio.
- Editar corridas cadastradas.
- Excluir corridas mediante confirmação.
- Validar os dados informados antes do salvamento.
- Armazenar os dados localmente em arquivo JSON.

### Exclusivas da interface gráfica

- Visualizar uma prévia do pace antes de salvar o treino.
- Consultar o resumo mensal por meio de seletores de mês e ano.
- Alternar entre o resumo mensal e o resumo geral.
- Identificar visualmente o treino em edição.
- Cancelar uma edição sem alterar os dados registrados.
- Atualizar automaticamente o histórico e o resumo após alterações.

### Exclusivas do terminal

- Consultar o resumo de um período personalizado, incluindo as datas
  inicial e final.
- Editar uma corrida mantendo os valores atuais ao pressionar Enter.
- Apagar todas as corridas, com a opção de criar um backup antes.
- Restaurar um backup com prévia dos dados e confirmação da substituição.

## Tecnologias

- Python.
- Módulos da biblioteca padrão:
  - `tkinter`: construção da interface gráfica.
  - `datetime`: manipulação e formatação de datas.
  - `calendar`: identificação do último dia de cada mês.
  - `json`: leitura e gravação dos dados.
  - `os`: manipulação de caminhos e arquivos.
  - `math`: validação de valores numéricos finitos.
- JSON para armazenamento local dos dados.

O projeto foi desenvolvido em ambiente Windows, utilizando
Python 3.15 e VS Code. Não utiliza bibliotecas externas.

## Como executar

É necessário ter o Python 3.12 ou superior instalado.
Para utilizar a interface gráfica, é necessário suporte ao Tkinter.

Abra o terminal na pasta do projeto e escolha uma das formas
de execução abaixo.

### Na interface gráfica

Execute:

```bash
python diario_corrida_gui.py
```

Utilize os campos e botões da janela para registrar, consultar
e gerenciar seus treinos.

### No terminal

Execute:

```bash
python diario_corrida.py
```

Escolha uma das opções do menu digitando o número correspondente.
Para encerrar o programa, digite `0`.

### Formato dos dados

- Distância: quilômetros (exemplo: `5.5`).
- Tempo: minutos (exemplo: `30.5`).
- Data: `DD/MM/AAAA` (exemplo: `20/12/2026`).

Utilize ponto como separador decimal.

## Como utilizar

### Consulta mensal

Na interface gráfica, selecione o mês e o ano desejados e clique
em **Consultar resumo**. Apenas os anos com corridas cadastradas
ficam disponíveis para seleção.

A consulta mensal altera apenas os indicadores do resumo.
O histórico continua exibindo todas as corridas cadastradas.

Para visualizar novamente os dados de todas as corridas,
clique em **Consultar resumo geral**.

## Armazenamento dos dados

As corridas ficam em `corridas.json`, na mesma pasta de `diario_corrida.py`. Quando esse arquivo ainda não existe, o programa começa com uma lista vazia e cria o arquivo no primeiro salvamento.

O salvamento grava os dados em um arquivo temporário antes de substituir o arquivo de destino. As alterações na lista usada pelo programa são confirmadas após o salvamento bem-sucedido.

Os backups usam nomes como `backup-2026-10-30_19-18-01.json` e ficam na mesma pasta do programa. Restaurar um backup substitui a lista atual de corridas.

O `.gitignore` mantém os dados de uso, os backups e os arquivos temporários fora do histórico do Git.

## Estado atual e próximos passos

O Diário de Corrida já pode ser utilizado pelo terminal ou pela
interface gráfica. Ambas as versões compartilham o mesmo histórico
de treinos.

As próximas etapas do projeto são:

- Revisar a organização do código e a documentação.
- Separar os dados do usuário dos arquivos do programa.
- Disponibilizar uma versão instalável para Windows.
- Permitir atualizações sem perda do histórico de treinos.
