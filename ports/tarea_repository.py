from abc import ABC, abstractmethod


class TareaRepository(ABC):

    @abstractmethod
    def listar(self):
        pass

    @abstractmethod
    def guardar(self, tarea):
        pass

    @abstractmethod
    def buscar(self, id):
        pass

    @abstractmethod
    def eliminar(self, id):
        pass