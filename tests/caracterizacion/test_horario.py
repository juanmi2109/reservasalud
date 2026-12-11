
from datetime import timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


@pytest.mark.parametrize(
    "hora,minuto,estado",
    [
        (7, 45, 422),
        (8, 0, 201),
        (8, 15, 201),
        (12, 0, 201),
        (19, 15, 201),
        (19, 30, 201),
        (19, 45, 422),
        (10, 7, 422),
    ],
    ids=[
        "07:45",
        "08:00",
        "08:15",
        "12:00",
        "19:15",
        "19:30",
        "19:45",
        "10:07",
    ],
)
def test_horario_reserva(
    cliente, buzon_sms, hora, minuto, estado
):
    inicio = dia_laborable(hora=hora, minuto=minuto)

    r = cliente.post(
        "/citas",
        json=solicitud(inicio=inicio.isoformat()),
    )

    assert r.status_code == estado

    if estado == 201:
        assert r.json()["inicio"] == inicio.isoformat()
        assert len(buzon_sms.mensajes()) == 1
    else:
        assert buzon_sms.mensajes() == []


@pytest.mark.parametrize(
    "dia_semana",
    [5, 6],
    ids=["sabado", "domingo"],
)
def test_no_permite_reservar_fin_de_semana(
    cliente, buzon_sms, dia_semana
):
    d = dia_laborable(dias_vista=14, hora=10)

    inicio = d + timedelta(
        days=dia_semana - d.weekday()
    )

    r = cliente.post(
        "/citas",
        json=solicitud(inicio=inicio.isoformat()),
    )

    assert r.status_code == 422
    assert buzon_sms.mensajes() == []


def test_cardiologia_ultimo_inicio(cliente, buzon_sms):
    inicio = dia_laborable(hora=19, minuto=30)

    r = cliente.post(
        "/citas",
        json=solicitud(
            especialidad="cardiologia",
            inicio=inicio.isoformat(),
        ),
    )

    assert r.status_code == 201

    # El comportamiento actual permite terminar a las 20:15.
    assert r.json()["fin"] == (
        inicio + timedelta(minutes=45)
    ).isoformat()

    assert len(buzon_sms.mensajes()) == 1
