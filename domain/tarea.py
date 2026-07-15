class Tarea:

    def __init__(self, id, titulo, descripcion, estado="Pendiente"):
        self.id = id
        self.titulo = titulo
        self.descripcion = descripcion
        self.estado = estado

    def cambiar_estado(self):
        if self.estado == "Pendiente":
            self.estado = "Completada"
        else:
            self.estado = "Pendiente"