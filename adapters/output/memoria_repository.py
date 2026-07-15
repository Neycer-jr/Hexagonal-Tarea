from ports.tarea_repository import TareaRepository


class MemoriaRepository(TareaRepository):

    def __init__(self):
        self.tareas = []

    def listar(self):
        return self.tareas

    def guardar(self, tarea):
        self.tareas.append(tarea)

    def buscar(self, id):

        for tarea in self.tareas:

            if tarea.id == id:
                return tarea

        return None

    def eliminar(self, id):

        self.tareas = [
            t for t in self.tareas
            if t.id != id
        ]