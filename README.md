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

### Recursos da interface gráfica

- Visualizar uma prévia do pace antes de salvar o treino.
- Consultar o resumo mensal por meio de seletores de mês e ano.
- Alternar entre o resumo mensal e o resumo geral.
- Identificar visualmente o treino em edição.
- Cancelar uma edição sem alterar os dados registrados.
- Atualizar automaticamente o histórico e o resumo após alterações.

### Recursos do terminal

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

### Requisitos

- Windows com a variável de ambiente `LOCALAPPDATA` disponível.
- Python 3.12 ou superior.
- Suporte ao Tkinter para utilizar a interface gráfica.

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

Os dados do usuário são armazenados separadamente dos arquivos
do programa, na seguinte pasta do Windows:

```text
%LOCALAPPDATA%\DiarioDeCorrida
```

Para acessar essa pasta, pressione `Win + R`, digite o caminho
acima e pressione Enter.

A pasta é criada automaticamente pelo programa, caso ainda
não exista.

### Histórico de corridas

As corridas são armazenadas no arquivo `corridas.json`.

Quando esse arquivo ainda não existe, o programa começa com
uma lista vazia e cria o arquivo no primeiro salvamento.

O terminal e a interface gráfica compartilham o mesmo histórico
de corridas.

O salvamento grava os dados em um arquivo temporário antes de
substituir o arquivo de destino. As alterações na lista utilizada
pelo programa são confirmadas após o salvamento bem-sucedido.

### Backups

Os backups são armazenados na mesma pasta de dados do usuário
e utilizam nomes como:

```text
backup-2026-12-21_09-24-07.json
```

A criação de backups antes de apagar todas as corridas e a
restauração de backups estão disponíveis pelo terminal.

A restauração de um backup substitui o histórico atual de
corridas após a confirmação do usuário.

### Migração de dados de versões anteriores

Versões anteriores armazenavam o histórico de corridas e os
backups na própria pasta do programa.

A migração desses arquivos não é automática.

Para transferir os dados antigos:

1. Execute a nova versão do programa para criar a pasta de dados.
2. Feche o programa.
3. Faça uma cópia de segurança dos arquivos antigos e atuais.
4. Localize o arquivo `corridas.json` na pasta da versão anterior.
5. Copie o arquivo para `%LOCALAPPDATA%\DiarioDeCorrida` somente
   se ainda não existir um arquivo com o mesmo nome no destino.
6. Copie os backups antigos, evitando substituir arquivos existentes.
7. Abra o programa e confira o histórico de corridas.

**Atenção:** se já existir um arquivo `corridas.json` na nova pasta,
não o substitua sem antes verificar seu conteúdo. O programa ainda
não oferece uma função para mesclar históricos de corridas.

## Estado atual e próximos passos

O Diário de Corrida já pode ser utilizado pelo terminal ou pela
interface gráfica. Os dados do usuário são armazenados separadamente
dos arquivos do programa.

As próximas etapas do projeto são:

- Revisar a organização do código e a documentação.
- Gerar uma versão executável para Windows.
- Disponibilizar uma versão instalável.
- Testar atualizações preservando o histórico de treinos.
