He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 2 · E026

## Entrada 1 — Preparación del entorno

- **Herramienta:** ChatGPT (OpenAI).
- **Prompt:** me tengo que instalar docker desktop
- **Código recibido:** comandos de comprobación de Docker y resolución de permisos.
- **Dónde lo usé:** Parte 0.
- **Propósito:** configurar Docker Desktop e integrarlo con WSL2.
- **Qué hace:** [Explicación propia sobre Docker y los permisos].
- **Evidencia de ejecución:** E1 y ejecución correcta de hello-world.

## Entrada 2 — Protección del repositorio

- **Herramienta:** ChatGPT (OpenAI).
- **Prompt:** ya he asignado a Samubrr, que hago ahora
- **Código recibido:** no aplica para la configuración gráfica del Ruleset.
- **Dónde lo usé:** Parte A.5.
- **Propósito:** proteger la rama main y configurar los requisitos de Pull Request.
- **Qué hace:** [Explicación propia del Ruleset].
- **Evidencia de ejecución:** E2 y E2b como comprobaciones relacionadas.

## Entrada 3 — Generación de evidencias

- **Herramienta:** ChatGPT (OpenAI).
- **Prompt:** [Consulta literal sobre la generación de evidencias].
- **Código recibido:** comandos registrados en los archivos E1, E2, E2b y E3 de `docs/evidencias/lab2/`.
- **Dónde lo usé:** Partes A.7 y B.2.
- **Propósito:** generar las evidencias del entorno, la protección de main y el funcionamiento de ReservaSalud.
- **Qué hace:** [Explicación propia de los comandos].
- **Evidencia de ejecución:** archivos E1, E2, E2b y E3.

## Entrada 4 — Reglas de negocio

- **Herramienta:** ChatGPT (OpenAI).
- **Prompt:** [Consulta original con el código de servicio_citas.py]
- **Código recibido:** solicitudes JSON para comprobar tres casos de rechazo
- **Dónde lo usé:** Parte B.3
- **Propósito:** comprender las validaciones del servicio y comprobar su funcionamiento
- **Qué hace:** [Explicación propia de las pruebas realizadas]
- **Evidencia de ejecución:** resultados registrados en la bitácora

## Entrada 5 — Arquitectura inicial

- **Herramienta:** ChatGPT (OpenAI)
- **Prompt:** En qué plataforma online se hace mejor
- **Código recibido:** no aplica
- **Dónde lo usé:** Parte B.4
- **Propósito:** comprender los componentes de ReservaSalud y sus dependencias externas
- **Qué hace:** [Explicación propia de las relaciones entre componentes]
- **Evidencia de ejecución:** no aplica (tutoría)

## Entrada 6 — Bitácora

- **Herramienta:** ChatGPT (OpenAI)
- **Prompt:** tú ponme el texto de la bitacora actualizada y yo lo pego y lo guardo
- **Código recibido:** no aplica
- **Dónde lo usé:** `docs/lab2-bitacora.md`
- **Propósito:** organizar las mediciones, los resultados y las evidencias del laboratorio
- **Qué hace:** [Indicar qué contenido se utilizó y qué respuestas redacté personalmente]
- **Evidencia de ejecución:** no aplica

## Entrada 7

- **Herramienta:** ChatGPT.
- **Prompt (literal, copiado tal cual):** estoy haciendo la siguiente tarea, voy por el paso E5 o asi, no lo sé seguro
- **Código recibido:** Corrección de la consulta SQL del método `historial` en `src/citas_api/servicio_citas.py`, utilizando el parámetro `:t` y el diccionario `{"t": tel}`.
- **Dónde lo usé:** Parte E, paso E.5, rama `fix/inyeccion-historial`.
- **Propósito:** Identificar el punto del laboratorio en el que me encontraba y recibir ayuda para corregir la consulta SQL vulnerable.
- **Qué hace:** [Explicar con mis propias palabras cómo funciona la consulta parametrizada y por qué evita la inyección SQL].
- **Evidencia de ejecución:** Evidencias E7a, E7b y E6 en `docs/evidencias/lab2/`. Resultado final de pytest: 32 passed.
