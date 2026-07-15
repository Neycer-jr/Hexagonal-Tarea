from flask import Blueprint, render_template, request, redirect

from application.tarea_service import TareaService
from adapters.output.memoria_repository import MemoriaRepository

tarea_bp = Blueprint("tareas", __name__)

repositorio = MemoriaRepository()
servicio = TareaService(repositorio)


@tarea_bp.route("/")
def inicio():
    return render_template(
        "index.html",
        tareas=servicio.listar()
    )


@tarea_bp.route("/agregar", methods=["POST"])
def agregar():

    titulo = request.form["titulo"]
    descripcion = request.form["descripcion"]

    if titulo.strip() != "":
        servicio.crear(titulo, descripcion)

    return redirect("/")


@tarea_bp.route("/estado/<int:id>")
def estado(id):

    servicio.cambiar_estado(id)

    return redirect("/")


@tarea_bp.route("/eliminar/<int:id>")
def eliminar(id):

    servicio.eliminar(id)

    return redirect("/")


@tarea_bp.route("/editar/<int:id>")
def editar(id):

    tarea = repositorio.buscar(id)

    if tarea is None:
        return redirect("/")

    return render_template(
        "editar.html",
        tarea=tarea
    )


@tarea_bp.route("/actualizar/<int:id>", methods=["POST"])
def actualizar(id):

    titulo = request.form["titulo"]
    descripcion = request.form["descripcion"]

    servicio.editar(
        id,
        titulo,
        descripcion
    )

    return redirect("/")