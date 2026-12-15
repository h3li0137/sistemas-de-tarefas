"""Interface gráfica (Tkinter) do Gerenciador de Tarefas.

A lógica de tarefas e a persistência ficam em ``tasks.py``; aqui fica
apenas a apresentação. Importar este módulo não abre nenhuma janela:
a interface só é criada quando ``run()`` é chamado (por ``main.py``).
"""

import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

from tasks import CATEGORIES, TaskManager


class TaskApp:
    """Janela principal do aplicativo."""

    def __init__(self, root, manager=None):
        self.root = root
        self.manager = manager or TaskManager()
        # Índices reais das tarefas exibidas na listbox, na mesma ordem.
        # É o que garante editar/remover a tarefa certa após pesquisar.
        self.displayed_indices = []

        root.title("📝 Gerenciador de Tarefas")
        root.geometry("500x500")
        root.resizable(False, False)

        style = ttk.Style()
        style.configure("TButton", font=("Segoe UI", 10))
        style.configure("TLabel", font=("Segoe UI", 10))
        style.configure("TEntry", font=("Segoe UI", 10))

        menu = tk.Menu(root)
        root.config(menu=menu)
        file_menu = tk.Menu(menu, tearoff=0)
        menu.add_cascade(label="Arquivo", menu=file_menu)
        file_menu.add_command(label="Salvar", command=self.save_tasks)
        file_menu.add_command(label="Carregar", command=self.load_tasks)
        file_menu.add_separator()
        file_menu.add_command(label="Sair", command=root.quit)

        top_frame = ttk.Frame(root)
        top_frame.pack(pady=10)

        self.entry = ttk.Entry(top_frame, width=40)
        self.entry.pack(side=tk.LEFT, padx=5)

        self.category_var = tk.StringVar(value=CATEGORIES[0])
        category_menu = ttk.OptionMenu(
            top_frame, self.category_var, CATEGORIES[0], *CATEGORIES)
        category_menu.pack(side=tk.LEFT, padx=5)

        add_button = ttk.Button(top_frame, text="➕ Adicionar",
                                command=self.add_task)
        add_button.pack(side=tk.LEFT, padx=5)

        self.listbox = tk.Listbox(root, width=90, height=10,
                                  font=("Segoe UI", 10))
        self.listbox.pack(pady=10)

        button_frame = ttk.Frame(root)
        button_frame.pack(pady=5)
        ttk.Button(button_frame, text="🗑️ Remover",
                   command=self.delete_task).grid(row=0, column=0, padx=5, pady=5)
        ttk.Button(button_frame, text="📝 Editar",
                   command=self.edit_task).grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(button_frame, text="🔍 Pesquisar",
                   command=self.search_tasks).grid(row=0, column=2, padx=5, pady=5)
        ttk.Button(button_frame, text="🧹 Remover Todas",
                   command=self.delete_all_tasks).grid(row=1, column=1, padx=5, pady=5)

        self.status_var = tk.StringVar(value="0 tarefas")
        status_bar = ttk.Label(root, textvariable=self.status_var,
                               relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X, pady=5)

        self.load_tasks()

    # -- exibição -----------------------------------------------------
    def refresh(self, displayed=None):
        """Redesenha a listbox a partir de ``(índice, título, categoria)``."""
        if displayed is None:
            displayed = self.manager.search("")
        self.displayed_indices = [index for index, _, _ in displayed]
        self.listbox.delete(0, tk.END)
        for _, title, category in displayed:
            self.listbox.insert(tk.END, f"{title} [{category}]")
        self.update_status()

    def update_status(self):
        self.status_var.set(f"{len(self.manager)} tarefas")

    def _selected_index(self):
        """Índice real da tarefa selecionada, ou ``None`` se não houver."""
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showwarning("Aviso", "Você deve selecionar uma tarefa.")
            return None
        return self.displayed_indices[selection[0]]

    # -- ações --------------------------------------------------------
    def add_task(self):
        try:
            self.manager.add(self.entry.get(), self.category_var.get())
        except ValueError:
            messagebox.showwarning("Aviso", "Você deve inserir uma tarefa.")
            return
        self.entry.delete(0, tk.END)
        self.save_tasks()
        self.refresh()

    def delete_task(self):
        index = self._selected_index()
        if index is None:
            return
        self.manager.remove(index)
        self.save_tasks()
        self.refresh()

    def edit_task(self):
        index = self._selected_index()
        if index is None:
            return
        old_title, old_category = self.manager.tasks[index]
        new_title = simpledialog.askstring(
            "Editar Tarefa", "Edite a tarefa:", initialvalue=old_title)
        if not new_title:
            return
        new_category = simpledialog.askstring(
            "Editar Categoria", "Edite a categoria:", initialvalue=old_category)
        if not new_category:
            return
        try:
            self.manager.edit(index, new_title, new_category)
        except ValueError:
            messagebox.showwarning("Aviso", "Tarefa e categoria são obrigatórias.")
            return
        self.save_tasks()
        self.refresh()

    def search_tasks(self):
        term = simpledialog.askstring(
            "Pesquisar Tarefas",
            "Digite o termo de pesquisa (vazio mostra todas):")
        if term is None:  # usuário cancelou
            return
        self.refresh(self.manager.search(term))

    def delete_all_tasks(self):
        if messagebox.askyesno(
                "Confirmação",
                "Tem certeza de que deseja remover todas as tarefas?"):
            self.manager.clear()
            self.save_tasks()
            self.refresh()

    def save_tasks(self):
        self.manager.save()

    def load_tasks(self):
        self.manager.load()
        self.refresh()


def run():
    """Cria a janela principal e inicia o loop da interface."""
    root = tk.Tk()
    TaskApp(root)
    root.mainloop()


if __name__ == "__main__":
    run()
