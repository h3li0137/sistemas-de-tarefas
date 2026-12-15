"""Lógica de tarefas e persistência do Gerenciador de Tarefas.

Este módulo não depende de interface gráfica, o que permite testar as
regras de negócio de forma isolada (veja ``tests/test_tasks.py``).

As tarefas são tuplas ``(título, categoria)`` e são persistidas em um
arquivo JSON no formato ``[["título", "categoria"], ...]``, o mesmo
formato usado pelas versões anteriores do aplicativo.
"""

import json
from pathlib import Path

CATEGORIES = ["Trabalho", "Pessoal", "Estudos"]
DEFAULT_PATH = "tasks.json"


def _validate(title, category):
    """Normaliza e valida título/categoria, retornando a tupla limpa."""
    title = (title or "").strip()
    category = (category or "").strip()
    if not title:
        raise ValueError("A tarefa não pode estar vazia.")
    if not category:
        raise ValueError("A categoria não pode estar vazia.")
    return title, category


class TaskManager:
    """Gerencia a lista de tarefas e sua persistência em JSON."""

    def __init__(self, path=DEFAULT_PATH):
        self.path = Path(path)
        self.tasks = []

    def __len__(self):
        return len(self.tasks)

    def add(self, title, category):
        """Adiciona uma tarefa e retorna o índice dela na lista."""
        self.tasks.append(_validate(title, category))
        return len(self.tasks) - 1

    def edit(self, index, title, category):
        """Substitui a tarefa no índice informado."""
        self.tasks[index] = _validate(title, category)

    def remove(self, index):
        """Remove e retorna a tarefa no índice informado."""
        return self.tasks.pop(index)

    def clear(self):
        """Remove todas as tarefas."""
        self.tasks.clear()

    def search(self, term):
        """Retorna ``[(índice_real, título, categoria), ...]`` filtrados.

        O índice real permite editar/remover a tarefa correta mesmo
        quando a lista exibida está filtrada pela pesquisa.
        """
        term = (term or "").strip().lower()
        if not term:
            return [(i, title, category)
                    for i, (title, category) in enumerate(self.tasks)]
        return [
            (i, title, category)
            for i, (title, category) in enumerate(self.tasks)
            if term in title.lower() or term in category.lower()
        ]

    def save(self):
        """Salva as tarefas no arquivo JSON (UTF-8, com acentos)."""
        with self.path.open("w", encoding="utf-8") as file:
            json.dump(self.tasks, file, ensure_ascii=False, indent=2)

    def load(self):
        """Carrega as tarefas do arquivo JSON, substituindo as atuais.

        Arquivo ausente, JSON inválido ou conteúdo fora do formato
        esperado resultam em lista vazia, sem levantar exceção e sem
        duplicar tarefas ao carregar mais de uma vez.
        """
        try:
            with self.path.open("r", encoding="utf-8") as file:
                loaded = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError, UnicodeDecodeError):
            self.tasks = []
            return self.tasks

        tasks = []
        if isinstance(loaded, list):
            for item in loaded:
                if (isinstance(item, (list, tuple)) and len(item) == 2
                        and all(isinstance(part, str) for part in item)):
                    title, category = item[0].strip(), item[1].strip()
                    if title and category:
                        tasks.append((title, category))
        self.tasks = tasks
        return self.tasks
