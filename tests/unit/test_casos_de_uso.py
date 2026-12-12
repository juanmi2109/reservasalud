"""Pruebas aisladas de las operaciones de ReservaSalud."""

from datetime import datetime, timedelta

import pytest

from citas_api.aplicacion.citas import (
    CancelarCita,
    ConsultarHistorial,
    ReservarCita,
)
from citas_api.dominio.errores import (
    CitaNoEncontrada,
    DatosNoValidos,
    OperacionNoPermitida,
    SinDisponibilidad,
)
from tests.unit.dobles import (
    NotificadorEspia,
    RelojFijo,
    RepositorioEnMemoria,
)

FECHA_ACTUAL = datetime(2026, 11, 23, 9)
FECHA_CITA = datetime(2026, 11, 30, 10)


@pytest.fixture
def entorno():
    repo = RepositorioEnMemoria()
    notificador = NotificadorEspia()
    reloj = RelojFijo(FECHA_ACTUAL)
    return repo, notificador, reloj


def crear_reserva(entorno, paciente="Paciente Uno", telefono="600111222"):
    repo, notificador, reloj = entorno
    reservar = ReservarCita(repo, notificador, reloj)
    return reservar(
        paciente,
        telefono,
        "dermatologia",
        FECHA_CITA.isoformat(),
    )


def test_reserva_correcta(entorno):
    repo, notificador, _ = entorno

    cita = crear_reserva(entorno, telefono="600 111 222")

    assert cita.id == 1
    assert cita.profesional.id == 4
    assert cita.telefono == "600111222"
    assert cita.fin - cita.inicio == timedelta(minutes=30)
    assert repo.obtener(cita.id) == cita

    assert len(notificador.enviados) == 1
    telefono, asunto, mensaje = notificador.enviados[0]

    assert telefono == cita.telefono
    assert asunto == "Cita confirmada"
    assert cita.profesional.nombre in mensaje
    assert "Ref. 1" in mensaje


def test_asigna_segundo_profesional(entorno):
    primera = crear_reserva(entorno)
    segunda = crear_reserva(entorno, "Paciente Dos", "600111333")

    assert primera.profesional.id == 4
    assert segunda.profesional.id == 5


def test_sin_disponibilidad_no_notifica(entorno):
    _, notificador, _ = entorno

    crear_reserva(entorno)
    crear_reserva(entorno, "Paciente Dos", "600111333")

    notificador.enviados.clear()

    with pytest.raises(SinDisponibilidad):
        crear_reserva(entorno, "Paciente Tres", "600111444")

    assert notificador.enviados == []


def test_especialidad_invalida(entorno):
    repo, notificador, reloj = entorno
    reservar = ReservarCita(repo, notificador, reloj)

    with pytest.raises(DatosNoValidos):
        reservar(
            "Paciente",
            "600111222",
            "desconocida",
            FECHA_CITA.isoformat(),
        )

    assert notificador.enviados == []


def test_cancelar_cita_inexistente(entorno):
    repo, notificador, reloj = entorno
    cancelar = CancelarCita(repo, notificador, reloj)

    with pytest.raises(CitaNoEncontrada):
        cancelar(999)

    assert notificador.enviados == []


def test_cancelar_cita_pasada(entorno):
    repo, notificador, reloj = entorno
    cita = crear_reserva(entorno)

    reloj.momento = cita.inicio + timedelta(minutes=1)
    notificador.enviados.clear()

    cancelar = CancelarCita(repo, notificador, reloj)

    with pytest.raises(OperacionNoPermitida):
        cancelar(cita.id)

    assert repo.obtener(cita.id).estado == "activa"
    assert notificador.enviados == []


@pytest.mark.parametrize(
    ("minutos", "permitida"),
    [
        (1441, True),
        (1440, True),
        (1439, False),
    ],
)
def test_limite_cancelacion_24_horas(entorno, minutos, permitida):
    repo, notificador, reloj = entorno
    cita = crear_reserva(entorno)

    reloj.momento = cita.inicio - timedelta(minutes=minutos)
    notificador.enviados.clear()

    cancelar = CancelarCita(repo, notificador, reloj)

    if permitida:
        cancelar(cita.id)

        assert repo.obtener(cita.id).estado == "cancelada"
        assert len(notificador.enviados) == 1
        assert notificador.enviados[0][1] == "Cita cancelada"
    else:
        with pytest.raises(OperacionNoPermitida):
            cancelar(cita.id)

        assert repo.obtener(cita.id).estado == "activa"
        assert notificador.enviados == []


def test_cancelar_cita_ya_cancelada(entorno):
    repo, notificador, reloj = entorno
    cita = crear_reserva(entorno)
    cancelar = CancelarCita(repo, notificador, reloj)

    cancelar(cita.id)
    notificador.enviados.clear()

    with pytest.raises(OperacionNoPermitida):
        cancelar(cita.id)

    assert notificador.enviados == []


def test_historial_filtra_por_telefono(entorno):
    repo, _, _ = entorno

    primera = crear_reserva(entorno)
    crear_reserva(entorno, "Paciente Dos", "600111333")

    consultar = ConsultarHistorial(repo)

    assert consultar("600 111 222") == [primera]
    assert consultar("699999999") == []
