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
- Consultar a versão do programa na barra de título.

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
Python 3.15 e VS Code.

Para execução pelo código-fonte, o programa utiliza apenas
módulos da biblioteca padrão do Python.

Para o empacotamento e a geração do instalador, são utilizadas
as seguintes ferramentas:

- PyInstaller: geração do executável e inclusão das dependências
  necessárias para execução.
- Inno Setup: criação do instalador para Windows.

## Como executar pelo código-fonte

### Requisitos

- Windows com a variável de ambiente `LOCALAPPDATA` disponível.
- Python 3.12 ou superior.
- Suporte ao Tkinter para utilizar a interface gráfica.

Abra o terminal na pasta do projeto e escolha uma das formas
de execução abaixo.

### Na interface gráfica

Execute:

```powershell
python diario_corrida_gui.py
```

Utilize os campos e botões da janela para registrar, consultar
e gerenciar seus treinos.

### No terminal

Execute:

```powershell
python diario_corrida.py
```

Escolha uma das opções do menu digitando o número correspondente.
Para encerrar o programa, digite `0`.

## Como utilizar

### Formato dos dados

- Distância: quilômetros (exemplo: `5.5`).
- Tempo: minutos (exemplo: `30.5`).
- Data: `DD/MM/AAAA` (exemplo: `20/12/2026`).

Utilize ponto como separador decimal.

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

## Empacotamento e geração do instalador

Esta etapa é destinada a quem deseja gerar o executável e o
instalador a partir do código-fonte.

### Ambiente de desenvolvimento utilizado

- Windows 11 de 64 bits.
- Python 3.15.0.
- PyInstaller 6.22.3.
- Inno Setup 7.1.1.

### Preparação do ambiente virtual

Na pasta do projeto, crie um ambiente virtual:

```powershell
python -m venv .venv
```

Instale as dependências de empacotamento:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-build.txt
```

### Geração do executável

Execute:

```powershell
.\.venv\Scripts\python.exe -m PyInstaller DiarioDeCorrida.spec
```

Os arquivos necessários para execução serão gerados em:

```text
dist\DiarioDeCorrida\
```

O executável depende dos demais arquivos dessa pasta.
Para utilizá-lo sem instalação, mantenha toda a estrutura gerada.

### Geração do instalador

1. Instale o Inno Setup.
2. Abra o arquivo `DiarioDeCorrida.iss` no Inno Setup.
3. Compile o script pressionando `Ctrl + F9`.

O instalador será gerado na pasta `instaladores/`.

### Geração de uma nova versão

1. Atualize a constante `VERSAO` em `diario_corrida_gui.py`.
2. Atualize `MyAppVersion` em `DiarioDeCorrida.iss`.
3. Gere novamente o executável com o PyInstaller.
4. Compile novamente o instalador com o Inno Setup.
5. Teste a instalação e a preservação dos dados do usuário.

Mantenha o mesmo `AppId` no script de instalação para que
as novas versões sejam identificadas como atualizações do
mesmo aplicativo.

### Arquivos gerados

As pastas `build/`, `dist/` e `instaladores/` contêm arquivos
gerados durante o processo de construção do programa e são
ignoradas pelo Git.

Os arquivos de configuração e as dependências necessárias
para reproduzir esse processo estão registrados no repositório.

## Estado atual do projeto

O Diário de Corrida possui uma versão funcional para Windows,
com interface gráfica, armazenamento local, sistema de backup
pelo terminal e instalador próprio.

A instalação e a atualização da versão 1.0.0 para a versão 1.0.1
foram testadas no Windows 11, com preservação do histórico de
corridas.

O projeto permanece aberto a melhorias e novas funcionalidades,
conforme a evolução dos meus estudos de programação.
