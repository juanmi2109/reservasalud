# Bitácora del Lab 2 · ReservaSalud

- **Código de estudiante:** E026
- **Repositorio:** https://github.com/juanmi2109/reservasalud
- **Revisor:** Samubrr

## Sesión 1 (Partes 0 a C)

### Parte 0 — Preparación del entorno

| Herramienta | Versión |
|---|---|
| Sistema operativo | Ubuntu 24.04 (WSL2) |
| Python | 3.12.3 |
| Git | 2.43.0 |
| GitHub CLI | 2.106.0 |
| VS Code | 1.148.0 |
| Docker | 29.10.1 |
| Docker Compose | 5.8.1 |
| GNU Make | 4.3 |

- Contenedor "oralab-26ai": no encontrado
- Prueba "hello-world": correcta
- Incidencia: permisos insuficientes para acceder al socket de Docker
- Comando utilizado para resolverla: "newgrp docker"

**¿Por qué necesitamos Docker Compose 2.x o superior?**

Porque el laboratorio utiliza el comando docker compose para gestionar conjuntamente los servicios de ReservaSalud: FastAPI, PostgreSQL y Mailpit

[Evidencia E1](evidencias/lab2/E1_20261202T200343Z.txt)

### Parte A — Configuración del repositorio

| Elemento | Resultado |
|---|---|
| Commits originales | 15 |
| Etiqueta inicial | "lab2-inicio" |
| Visibilidad | Pública |
| Revisor asignado | Samubrr |
| Plantilla de PR | ".github/pull_request_template.md" |
| Ruleset | "main protegida" |
| Estado del Ruleset | Active |
| Aprobaciones obligatorias | 0 |
| Bypass list | Vacía |
| Push directo a main | Rechazado |
| Código de error | GH013 |
| Código de salida | 1 |
| Dependabot | Activado |

**Pull Requests:**

- [PR #3 — Activación de la plantilla de Pull Request](https://github.com/juanmi2109/reservasalud/pull/3)
- [PR #6 — Declaración de IA y evidencias iniciales](https://github.com/juanmi2109/reservasalud/pull/6)

**Evidencias:**

- [E2 — Push directo a main rechazado](evidencias/lab2/E2_20261202T200357Z.txt)
- [E2b — Ruleset activo](evidencias/lab2/E2b_20261202T201443Z.txt)

**Diferencia entre utilizar código generado por IA correctamente declarado y dejar que un agente realice los commits:**

Utilizar la IA como herramienta de apoyo forma parte del aprendizaje, mientras que delegar los commits incumple el requisito de que seas tú quien controle e incorpore los cambios al repositorio

### Parte B — Puesta en marcha y exploración funcional

#### B.1 — Arranque de ReservaSalud

Comandos ejecutados:

- `make entorno`
- `source .venv/bin/activate`
- `make arrancar`
- `docker compose ps`

| Servicio | Puerto externo | Estado |
|---|---|---|
| PostgreSQL 17.12 | 15432 | Healthy |
| Mailpit 1.34.0 | 18025 | Healthy |
| SMTP | 11025 | Disponible |
| FastAPI | 18000 | Up |

- Swagger: http://localhost:18000/docs
- Mailpit: http://localhost:18025

**Incidencias y resolución:**

[Explicar el error de conexión con el motor de Docker y cómo se resolvió al abrir Docker Desktop.]

#### B.2 — Reserva, historial y SMS

Resultados de la evidencia E3:

| Dato | Resultado |
|---|---|
| Identificador de la cita | 3 |
| Paciente ficticio | Paciente Prueba Tres |
| Especialidad | Cardiología |
| Profesional | Dra. Lucía Ferrer |
| Fecha | 15/12/2026 |
| Hora de inicio | 11:00 |
| Hora de fin | 11:45 |
| Duración | 45 minutos |
| Estado | Activa |
| SMS recibido en Mailpit | Sí |
| Referencia del SMS | 3 |
| Código de salida | 0 |

[Evidencia E3 — Reserva creada, historial y SMS en Mailpit](evidencias/lab2/E3_20261209T165354Z.txt)

#### B.3 — Reglas de negocio

**Pruebas de rechazo realizadas:**

| Prueba | Código HTTP | Mensaje esperado según el código |
|---|---|---|
| Especialidad desconocida | 422 | Especialidad desconocida |
| Reserva en fin de semana | 422 | La consulta no abre en fin de semana |
| Reserva fuera del horario | 422 | Fuera del horario de consulta |

Resultado comunicado: las tres pruebas superadas.

**Reglas de negocio del método "reservar()":**

[Enumerar las reglas identificadas, sus códigos HTTP y sus mensajes.]

**Reglas de negocio del método "cancelar()":**

[Enumerar las reglas identificadas, sus códigos HTTP y sus mensajes.]

#### B.4 — Mapa de componentes

![Arquitectura inicial de ReservaSalud](arquitectura-inicial.png)

**¿Cuántas flechas rojas aparecen en el mapa?**

Aparecen 3

**¿Qué implica esto para probar "reservar()" sin arrancar Docker?**

que no podemos probar reservar() de forma aislada fácilmente, porque está directamente acoplado a tres dependencias externas, PostgreSQL, Mailpit y Reloj del sistema

### Parte C — Diagnóstico de calidad

Pendiente

---

## Sesión 2 (Partes D a F)

Pendiente

## Sesión 3 (Partes G y H)

Pendiente

## Sesión 4 (Partes I y J)

Pendiente