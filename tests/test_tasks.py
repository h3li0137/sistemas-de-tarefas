"""Testes da lógica de tarefas (``tasks.py``).

Rode a partir da raiz do projeto com:
    python -m unittest discover -s tests -v
"""

import json
import tempfile
import unittest
from pathlib import Path

from tasks import TaskManager


class TaskManagerTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "tasks.json"
        self.manager = TaskManager(self.path)

    def tearDown(self):
        self.tmp.cleanup()

    def test_add_strips_whitespace(self):
        self.manager.add("  Estudar Python  ", " Estudos ")
        self.assertEqual(self.manager.tasks, [("Estudar Python", "Estudos")])

    def test_add_rejects_empty_title_or_category(self):
        with self.assertRaises(ValueError):
            self.manager.add("   ", "Trabalho")
        with self.assertRaises(ValueError):
            self.manager.add("Tarefa", "")
        self.assertEqual(len(self.manager), 0)

    def test_edit_and_remove(self):
        self.manager.add("Comprar leite", "Pessoal")
        self.manager.add("Reunião", "Trabalho")
        self.manager.edit(0, "Comprar pão", "Pessoal")
        self.assertEqual(self.manager.tasks[0], ("Comprar pão", "Pessoal"))
        removed = self.manager.remove(1)
        self.assertEqual(removed, ("Reunião", "Trabalho"))
        self.assertEqual(len(self.manager), 1)

    def test_clear(self):
        self.manager.add("A", "Trabalho")
        self.manager.add("B", "Pessoal")
        self.manager.clear()
        self.assertEqual(len(self.manager), 0)

    def test_search_returns_real_indices(self):
        # Regressão: após pesquisar, editar/remover precisa atingir a
        # tarefa real, não a posição dela na lista filtrada.
        self.manager.add("Estudar SQL", "Estudos")
        self.manager.add("Pagar boleto", "Pessoal")
        self.manager.add("Estudar Tkinter", "Estudos")
        results = self.manager.search("estudar")
        self.assertEqual([index for index, _, _ in results], [0, 2])
        self.manager.remove(results[1][0])
        self.assertEqual(
            self.manager.tasks,
            [("Estudar SQL", "Estudos"), ("Pagar boleto", "Pessoal")],
        )

    def test_search_by_category_and_empty_term(self):
        self.manager.add("Relatório", "Trabalho")
        self.manager.add("Academia", "Pessoal")
        self.assertEqual(len(self.manager.search("trabalho")), 1)
        self.assertEqual(len(self.manager.search("")), 2)
        self.assertEqual(self.manager.search("inexistente"), [])

    def test_save_and_load_round_trip_with_accents(self):
        self.manager.add("Reunião de apresentação", "Trabalho")
        self.manager.save()
        other = TaskManager(self.path)
        other.load()
        self.assertEqual(other.tasks,
                         [("Reunião de apresentação", "Trabalho")])
        # O arquivo é UTF-8 legível, sem escapes \uXXXX.
        self.assertIn("Reunião", self.path.read_text(encoding="utf-8"))

    def test_load_missing_file_gives_empty_list(self):
        self.manager.add("Antiga", "Pessoal")
        self.manager.load()  # arquivo ainda não existe
        self.assertEqual(self.manager.tasks, [])

    def test_load_invalid_json_gives_empty_list(self):
        self.path.write_text("{isso não é json", encoding="utf-8")
        self.manager.load()
        self.assertEqual(self.manager.tasks, [])

    def test_load_ignores_malformed_entries(self):
        self.path.write_text(
            json.dumps([["Válida", "Estudos"], ["sem categoria"],
                        [42, "Trabalho"], "texto solto"]),
            encoding="utf-8",
        )
        self.manager.load()
        self.assertEqual(self.manager.tasks, [("Válida", "Estudos")])

    def test_reloading_does_not_duplicate(self):
        self.manager.add("Única", "Pessoal")
        self.manager.save()
        self.manager.load()
        self.manager.load()
        self.assertEqual(self.manager.tasks, [("Única", "Pessoal")])


if __name__ == "__main__":
    unittest.main()
