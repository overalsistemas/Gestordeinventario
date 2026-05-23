from models.inventario_model import insertar, obtener_todos, eliminar
from utils.validators import validar_condicion


def agregar_equipo(data):
    if not validar_condicion(data["condicion"]):
        return "ERROR_CONDICION"

    insertar(
        data["equipo"],
        data["responsable"],
        data["area"],
        data["descripcion"],
        data["etiqueta"],
        data["condicion"],
        data["validacion"]
    )
    return "OK"


def listar():
    return obtener_todos()


def borrar(etiqueta):
    eliminar(etiqueta)
    return "OK"