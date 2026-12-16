# Sistema de Tarefas

Aplicativo desktop em Python para organizar as tarefas do dia a dia, com interface gráfica em Tkinter e persistência local em JSON.

Projeto de estudos desenvolvido para praticar programação em Python, construção de interfaces gráficas, manipulação de arquivos e testes automatizados.

## Funcionalidades

- Adicionar tarefas com categoria (Trabalho, Pessoal ou Estudos)
- Editar tarefas e categorias já cadastradas
- Remover uma tarefa selecionada ou todas de uma vez, com confirmação
- Pesquisar tarefas por texto ou categoria (pesquisa vazia mostra todas)
- Salvar e carregar as tarefas automaticamente em `tasks.json`
- Barra de status com a quantidade de tarefas cadastradas
- Menu de arquivo com opções de salvar, carregar e sair

## Tecnologias

- Python 3 (somente biblioteca padrão, sem dependências externas)
- Tkinter para a interface gráfica
- JSON para persistência local dos dados
- `unittest` para os testes automatizados

## Como executar

Pré-requisito: Python 3 instalado, com suporte a Tkinter.

```bash
git clone https://github.com/h3li0137/sistemas-de-tarefas.git
cd sistemas-de-tarefas
python main.py
```

Para executar em modo de depuração, com logs mais detalhados:

```bash
python main.py --debug
```

## Como rodar os testes

Os testes cobrem a lógica de tarefas e a persistência (adicionar, editar, remover, pesquisar, salvar/carregar, arquivo ausente e JSON inválido) e não abrem a interface gráfica:

```bash
python -m unittest discover -s tests -v
```

## Estrutura do projeto

```
├── main.py            # Ponto de entrada: argumentos, logging e início da GUI
├── gui.py             # Interface gráfica (Tkinter), sem regras de negócio
├── tasks.py           # Lógica de tarefas e persistência em JSON (testável)
├── tests/
│   └── test_tasks.py  # Testes automatizados da lógica de tarefas
├── docs/
│   └── arquitetura.svg # Diagrama da arquitetura do aplicativo
└── pyproject.toml     # Metadados do projeto
```

A separação entre `tasks.py` (lógica) e `gui.py` (apresentação) permite testar as regras do aplicativo sem abrir a janela, e `main.py` é o único ponto de entrada. O arquivo `tasks.json` é gerado localmente em tempo de execução e não é versionado.

## Arquitetura

![Diagrama da arquitetura do Sistema de Tarefas](docs/arquitetura.svg)

*Diagrama da arquitetura (não é uma captura de tela): a interface Tkinter conversa com a lógica de tarefas, que persiste os dados em JSON local.*

## Persistência

As tarefas são salvas no arquivo `tasks.json` (UTF-8), no mesmo diretório do projeto, sempre que uma tarefa é adicionada, editada ou removida. Ao abrir o aplicativo, as tarefas salvas são carregadas automaticamente; se o arquivo não existir ou estiver inválido, o aplicativo começa com a lista vazia.

## O que foi aprendido

- Construção de interfaces gráficas com Tkinter (`ttk`, menus, listbox e diálogos)
- Separação de responsabilidades: interface, lógica de negócio e persistência em módulos distintos
- Leitura e escrita de arquivos JSON com tratamento de erros (arquivo ausente, JSON inválido)
- Testes automatizados com `unittest`, incluindo testes de regressão para bugs já corrigidos
- Fluxo de trabalho com Git/GitHub: branch, pull request e merge

## Próximos passos

- Marcar tarefas como concluídas
- Adicionar prazo/prioridade às tarefas e ordenação da lista
- Permitir filtrar por categoria com um clique
- Adicionar um print da interface neste README

## Autor

Helio — estudante de Análise e Desenvolvimento de Sistemas (ADS), em busca de oportunidades júnior em tecnologia.
