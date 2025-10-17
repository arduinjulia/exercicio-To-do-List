import unittest
from todo import ToDoList, Tarefa

class TestToDoList(unittest.TestCase):
    def setUp(self):
        self.todo = ToDoList()

    def test_adicionar_tarefa_valida(self):
        tarefa = self.todo.adicionar_tarefa("Estudar", "Ler capítulo 3")
        self.assertEqual(tarefa.nome, "Estudar")
        self.assertEqual(tarefa.descricao, "Ler capítulo 3")
        self.assertEqual(tarefa.status, "em andamento")

    def test_adicionar_tarefa_sem_nome(self):
        with self.assertRaises(ValueError):
            self.todo.adicionar_tarefa("", "Sem nome")

    def test_marcar_como_concluida(self):
        tarefa = self.todo.adicionar_tarefa("Estudar", "Ler capítulo 3")
        tarefa.marcar_concluida()
        self.assertEqual(tarefa.status, "concluída")

    def test_marcar_duas_vezes_concluida(self):
        tarefa = self.todo.adicionar_tarefa("Estudar", "Ler capítulo 3")
        tarefa.marcar_concluida()
        with self.assertRaises(ValueError):
            tarefa.marcar_concluida()

    def test_marcar_em_andamento(self):
        tarefa = self.todo.adicionar_tarefa("Estudar", "Ler capítulo 3")
        tarefa.marcar_em_andamento()
        self.assertEqual(tarefa.status, "em andamento")

    def test_marcar_em_andamento_apos_concluir(self):
        tarefa = self.todo.adicionar_tarefa("Estudar", "Ler capítulo 3")
        tarefa.marcar_concluida()
        with self.assertRaises(ValueError):
            tarefa.marcar_em_andamento()

    def test_editar_tarefa(self):
        tarefa = self.todo.adicionar_tarefa("Estudar", "Ler capítulo 3")
        tarefa.editar("Estudar mais", "Ler capítulos 3 e 4")
        self.assertEqual(tarefa.nome, "Estudar mais")
        self.assertEqual(tarefa.descricao, "Ler capítulos 3 e 4")

    def test_editar_tarefa_nome_vazio(self):
        tarefa = self.todo.adicionar_tarefa("Estudar", "Ler capítulo 3")
        with self.assertRaises(ValueError):
            tarefa.editar("", "Nova descrição")

    def test_excluir_tarefa(self):
        tarefa = self.todo.adicionar_tarefa("Estudar", "Ler capítulo 3")
        self.todo.excluir_tarefa("Estudar")
        self.assertEqual(len(self.todo.tarefas), 0)

    def test_excluir_tarefa_inexistente(self):
        with self.assertRaises(ValueError):
            self.todo.excluir_tarefa("Inexistente")

if __name__ == "__main__":
    unittest.main()
