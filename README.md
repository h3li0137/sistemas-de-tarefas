# Sistema de Tarefas

Aplicativo desktop em Python para organizar as tarefas do dia a dia, com interface gráfica em Tkinter e persistência local em JSON.

Projeto de estudos desenvolvido para praticar programação em Python, construção de interfaces gráficas e manipulação de arquivos.

## Funcionalidades

- Adicionar tarefas com categoria (Trabalho, Pessoal ou Estudos)
- Editar tarefas e categorias já cadastradas
- Remover uma tarefa selecionada ou todas de uma vez, com confirmação
- Pesquisar tarefas por texto ou categoria
- Salvar e carregar as tarefas automaticamente em `tasks.json`
- Barra de status com a quantidade de tarefas cadastradas
- Menu de arquivo com opções de salvar, carregar e sair

## Tecnologias

- Python 3
- Tkinter (biblioteca padrão do Python, sem dependências externas)
- JSON para persistência local dos dados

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

## Estrutura do projeto

```
├── main.py        # Ponto de entrada: logging, argumentos e inicialização
├── gui.py         # Interface gráfica e regras de manipulação das tarefas
├── tasks.json     # Arquivo local onde as tarefas são salvas
└── pyproject.toml # Metadados do projeto
```

## Persistência

As tarefas são salvas no arquivo `tasks.json`, no mesmo diretório do projeto, sempre que uma tarefa é adicionada, editada ou removida. Ao abrir o aplicativo, as tarefas salvas são carregadas automaticamente.

## Autor

Helio — estudante de Análise e Desenvolvimento de Sistemas (ADS), em busca de oportunidades júnior em tecnologia.
