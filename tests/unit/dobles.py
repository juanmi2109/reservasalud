"""Dobles para probar los casos de uso sin infraestructura externa."""

from dataclasses import replace
from datetime import datetime

from citas_api.dominio.modelos import Cita, Profesional

PROFESIONALES = [
    Profesional(1, "Dra. Lucía Ferrer", "cardiologia"),
    Profesional(2, "Dr. Andrés Molina", "cardiologia"),
    Profesional(4, "Dr. Pablo Santos", "dermatologia"),
    Profesional(5, "Dra. Elena Vidal", "dermatologia"),
]


class RepositorioEnMemoria:
    """Fake del repositorio de citas."""

    def __init__(self, profesionales=None):
        self.profesionales = list(PROFESIONALES if profesionales is None else profesionales)
        self.citas: dict[int, Cita] = {}
        self.siguiente_id = 1

    def profesionales_de(self, especialidad: str) -> list[Profesional]:
        return [
            profesional
            for profesional in self.profesionales
            if profesional.especialidad == especialidad
        ]

    def citas_activas_de(self, profesional_id: int) -> list[Cita]:
        return [
            cita
            for cita in self.citas.values()
            if cita.profesional.id == profesional_id and cita.estado == "activa"
        ]

    def guardar(self, cita: Cita) -> Cita:
        identificador = self.siguiente_id
        guardada = replace(cita, id=identificador)
        self.citas[identificador] = guardada
        self.siguiente_id += 1
        return guardada

    def obtener(self, cita_id: int) -> Cita | None:
        return self.citas.get(cita_id)

    def actualizar(self, cita: Cita) -> None:
        if cita.id is None or cita.id not in self.citas:
            raise ValueError("La cita no existe en el repositorio")
        self.citas[cita.id] = cita

    def historial(self, telefono: str) -> list[Cita]:
        resultado = [cita for cita in self.citas.values() if cita.telefono == telefono]
        return sorted(resultado, key=lambda cita: cita.inicio)


class NotificadorEspia:
    """Spy que registra las notificaciones enviadas."""

    def __init__(self):
        self.enviados: list[tuple[str, str, str]] = []

    def enviar(self, telefono: str, asunto: str, texto: str) -> None:
        self.enviados.append((telefono, asunto, texto))


class RelojFijo:
    """Stub que devuelve una fecha controlada por la prueba."""

    def __init__(self, momento: datetime):
        self.momento = momento

    def ahora(self) -> datetime:
        return self.momento
