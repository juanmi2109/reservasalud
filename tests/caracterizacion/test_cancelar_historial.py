
from tests.caracterizacion.conftest import dia_laborable, solicitud


def test_cancelar_cita_envia_sms(cliente, buzon_sms):
    inicio = dia_laborable(hora=10)

    reserva = cliente.post(
        "/citas",
        json=solicitud(inicio=inicio.isoformat()),
    )

    assert reserva.status_code == 201
    cita_id = reserva.json()["id"]

    r = cliente.delete(f"/citas/{cita_id}")

    assert r.status_code == 204
    assert r.content == b""

    mensajes = buzon_sms.mensajes()

    assert len(mensajes) == 2
    assert mensajes[-1]["asunto"] == "Cita cancelada"
    assert mensajes[-1]["para"] == (
        "34600111222@sms.reservasalud.test"
    )

    esperado = (
        f"ReservaSalud: se ha cancelado su cita de "
        f"dermatologia del {inicio:%d/%m/%Y} "
        f"a las {inicio:%H:%M}. Ref. {cita_id}"
    )

    assert mensajes[-1]["texto"] == esperado


def test_cancelar_dos_veces(cliente, buzon_sms):
    reserva = cliente.post("/citas", json=solicitud())
    assert reserva.status_code == 201

    cita_id = reserva.json()["id"]

    r1 = cliente.delete(f"/citas/{cita_id}")
    r2 = cliente.delete(f"/citas/{cita_id}")

    assert r1.status_code == 204
    assert r2.status_code == 409
    assert r2.json() == {
        "detail": "La cita ya estaba cancelada"
    }

    assert len(buzon_sms.mensajes()) == 2


def test_cancelar_cita_inexistente(cliente, buzon_sms):
    r = cliente.delete("/citas/999999")

    assert r.status_code == 404
    assert r.json() == {
        "detail": "La cita no existe"
    }
    assert buzon_sms.mensajes() == []


def test_cancelar_libera_hueco(cliente, buzon_sms):
    datos = solicitud()

    r1 = cliente.post("/citas", json=datos)
    r2 = cliente.post("/citas", json=datos)

    assert r1.status_code == 201
    assert r2.status_code == 201

    profesional = r1.json()["profesional"]
    cita_id = r1.json()["id"]

    cancelacion = cliente.delete(f"/citas/{cita_id}")

    assert cancelacion.status_code == 204

    r3 = cliente.post("/citas", json=datos)

    assert r3.status_code == 201
    assert r3.json()["profesional"] == profesional
    assert len(buzon_sms.mensajes()) == 4


def test_historial_ordenado_y_estados(cliente):
    inicio1 = dia_laborable(hora=9)
    inicio2 = dia_laborable(hora=12)

    telefono = "+34600111222"

    r2 = cliente.post(
        "/citas",
        json=solicitud(
            telefono=telefono,
            inicio=inicio2.isoformat(),
        ),
    )

    r1 = cliente.post(
        "/citas",
        json=solicitud(
            telefono=telefono,
            inicio=inicio1.isoformat(),
        ),
    )

    assert r1.status_code == 201
    assert r2.status_code == 201

    cancelacion = cliente.delete(
        f"/citas/{r1.json()['id']}"
    )

    assert cancelacion.status_code == 204

    r = cliente.get(f"/pacientes/{telefono}/citas")

    assert r.status_code == 200

    historial = r.json()

    assert len(historial) == 2
    assert historial[0]["id"] == r1.json()["id"]
    assert historial[1]["id"] == r2.json()["id"]
    assert historial[0]["inicio"] == inicio1.isoformat()
    assert historial[1]["inicio"] == inicio2.isoformat()
    assert historial[0]["estado"] == "cancelada"
    assert historial[1]["estado"] == "activa"


def test_historial_paciente_sin_citas(cliente):
    r = cliente.get("/pacientes/+34600999999/citas")

    assert r.status_code == 200
    assert r.json() == []


def test_especialidades_y_duraciones(cliente):
    r = cliente.get("/especialidades")

    assert r.status_code == 200

    assert r.json() == [
        {
            "especialidad": "cardiologia",
            "duracion_min": 45,
        },
        {
            "especialidad": "dermatologia",
            "duracion_min": 30,
        },
        {
            "especialidad": "medicina_general",
            "duracion_min": 30,
        },
    ]
