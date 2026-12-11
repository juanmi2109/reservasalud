
from datetime import datetime, timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


def test_cardiologia_dura_45_minutos(cliente):
    inicio = dia_laborable(hora=9)

    r = cliente.post(
        "/citas",
        json=solicitud(
            especialidad="cardiologia",
            inicio=inicio.isoformat(),
        ),
    )

    assert r.status_code == 201
    assert r.json()["fin"] == (
        inicio + timedelta(minutes=45)
    ).isoformat()
    assert r.json()["profesional"] == "Dra. Lucía Ferrer"


def test_asigna_siguiente_profesional(cliente, buzon_sms):
    datos = solicitud()

    r1 = cliente.post("/citas", json=datos)
    r2 = cliente.post("/citas", json=datos)

    assert r1.status_code == 201
    assert r2.status_code == 201
    assert r1.json()["profesional"] == "Dr. Pablo Santos"
    assert r2.json()["profesional"] == "Dra. Elena Vidal"
    assert len(buzon_sms.mensajes()) == 2


def test_sin_profesionales_libres(cliente, buzon_sms):
    datos = solicitud(especialidad="dermatologia")

    r1 = cliente.post("/citas", json=datos)
    r2 = cliente.post("/citas", json=datos)
    r3 = cliente.post("/citas", json=datos)

    assert r1.status_code == 201
    assert r2.status_code == 201
    assert r3.status_code == 409
    assert r3.json() == {
        "detail": "No hay profesionales libres"
    }
    assert len(buzon_sms.mensajes()) == 2


def test_normaliza_telefono_con_espacios(cliente, buzon_sms):
    r = cliente.post(
        "/citas",
        json=solicitud(telefono="+34 600 111 222"),
    )

    assert r.status_code == 201

    mensajes = buzon_sms.mensajes()

    assert len(mensajes) == 1
    assert mensajes[0]["para"] == (
        "34600111222@sms.reservasalud.test"
    )


def test_texto_exacto_sms_confirmacion(cliente, buzon_sms):
    inicio = dia_laborable(hora=10)

    r = cliente.post(
        "/citas",
        json=solicitud(inicio=inicio.isoformat()),
    )

    assert r.status_code == 201

    mensajes = buzon_sms.mensajes()
    esperado = (
        f"ReservaSalud: cita de dermatologia el "
        f"{inicio:%d/%m/%Y} a las {inicio:%H:%M} "
        f"con Dr. Pablo Santos. Ref. {r.json()['id']}"
    )

    assert len(mensajes) == 1
    assert mensajes[0]["asunto"] == "Cita confirmada"
    assert mensajes[0]["texto"] == esperado


@pytest.mark.parametrize(
    "cambios,detalle",
    [
        (
            {"especialidad": "desconocida"},
            "Especialidad desconocida",
        ),
        (
            {"paciente": ""},
            "Faltan datos del paciente",
        ),
        (
            {"telefono": "123"},
            "Teléfono no válido",
        ),
        (
            {"telefono": "600-111-222"},
            "Teléfono no válido",
        ),
        (
            {"inicio": "fecha-incorrecta"},
            "Fecha no válida",
        ),
        (
            {
                "inicio": (
                    datetime.now() - timedelta(days=7)
                ).isoformat()
            },
            "No se puede reservar en el pasado",
        ),
    ],
    ids=[
        "especialidad-desconocida",
        "paciente-vacio",
        "telefono-corto",
        "telefono-con-guiones",
        "fecha-ilegible",
        "fecha-pasada",
    ],
)
def test_reservas_invalidas(cliente, buzon_sms, cambios, detalle):
    r = cliente.post("/citas", json=solicitud(**cambios))

    assert r.status_code == 422
    assert r.json() == {"detail": detalle}
    assert buzon_sms.mensajes() == []


def test_cardiologia_citas_solapadas(cliente, buzon_sms):
    inicio1 = dia_laborable(hora=10, minuto=0)
    inicio2 = dia_laborable(hora=10, minuto=15)

    r1 = cliente.post(
        "/citas",
        json=solicitud(
            especialidad="cardiologia",
            inicio=inicio1.isoformat(),
        ),
    )

    r2 = cliente.post(
        "/citas",
        json=solicitud(
            especialidad="cardiologia",
            inicio=inicio2.isoformat(),
        ),
    )

    assert r1.status_code == 201
    assert r2.status_code == 201
    assert r1.json()["profesional"] == "Dra. Lucía Ferrer"
    assert r2.json()["profesional"] == "Dra. Lucía Ferrer"
    assert len(buzon_sms.mensajes()) == 2
