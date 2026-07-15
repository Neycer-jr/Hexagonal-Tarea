from domain.tarea import Tarea


class TareaService:

    def __init__(self, repository):
        self.repository = repository

    def listar(self):
        return self.repository.listar()

    def crear(self, titulo, descripcion):

        tareas = self.repository.listar()

        nueva = Tarea(
            len(tareas)+1,
            titulo,
            descripcion
        )

        self.repository.guardar(nueva)

    def cambiar_estado(self, id):

        tarea = self.repository.buscar(id)

        if tarea:
            tarea.cambiar_estado()

    def editar(self, id, titulo, descripcion):

        tarea = self.repository.buscar(id)

        if tarea:
            tarea.titulo = titulo
            tarea.descripcion = descripcion

    def eliminar(self, id):
        self.repository.eliminar(id)