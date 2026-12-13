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

Al principio WSL no podía conectarse al motor de Docker. El problema se resolvió al abrir Docker Desktop y volver a ejecutar los comandos de arranque. Después se pudo comprobar que PostgreSQL y Mailpit estaban funcionando.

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

| Regla | HTTP si no se cumple | Mensaje |
|---|---:|---|
| Especialidad conocida | 422 | Especialidad desconocida |
| Paciente y teléfono informados | 422 | Faltan datos del paciente |
| Teléfono válido, con al menos 9 dígitos | 422 | Teléfono no válido |
| Fecha válida | 422 | Fecha no válida |
| La cita no puede estar en el pasado | 422 | No se puede reservar en el pasado |
| La consulta abre de lunes a viernes | 422 | La consulta no abre en fin de semana |
| Inicio en intervalos de 15 minutos | 422 | Las citas empiezan cada 15 minutos |
| Inicio entre las 08:00 y las 19:30 | 422 | Fuera del horario de consulta |
| Debe haber un profesional disponible | 409 | No hay profesionales libres |

Si la reserva es correcta, se devuelve HTTP 201 y se envía una notificación. La duración es de 45 minutos para cardiología y 30 minutos para dermatología y medicina general.

**Reglas de negocio del método "cancelar()":**

| Regla | HTTP si no se cumple | Mensaje |
|---|---:|---|
| La cita debe existir | 404 | La cita no existe |
| La cita debe estar activa | 409 | La cita ya estaba cancelada |
| La cita no puede haber pasado | 409 | La cita ya ha pasado |
| Deben quedar al menos 24 horas | 409 | Solo se puede cancelar con 24 horas de antelación |

Si se cumplen las condiciones, se cancela la cita, se envía una notificación y se devuelve HTTP 204.

#### B.4 — Mapa de componentes

![Arquitectura inicial de ReservaSalud](arquitectura-inicial.png)

**¿Cuántas flechas rojas aparecen en el mapa?**

Aparecen 3

**¿Qué implica esto para probar "reservar()" sin arrancar Docker?**

que no podemos probar reservar() de forma aislada fácilmente, porque está directamente acoplado a tres dependencias externas, PostgreSQL, Mailpit y Reloj del sistema

### Parte C — Diagnóstico de calidad

#### C.1 — Línea base de SonarQube Cloud

Proyecto: `juanmi2109_reservasalud`.

Se ha realizado el análisis automático de la rama `main` sin modificar el código original.

| Métrica | Valor |
|---|---:|
| Líneas de código | 431 |
| Maintainability Rating | A |
| Maintainability Issues (Summary) | 0 |
| Reliability Issues | 18 |
| Security Issues | 7 |
| Security Hotspots | 0 |
| Deuda técnica | 36 minutos |
| Ratio de deuda técnica | 0,3 % |
| Duplicación | 0,0 % |
| Quality Gate | Not computed |

[Evidencia E4 — Línea base de SonarQube Cloud](evidencias/lab2/E4_20261210T173311Z.txt)

#### C.2 — Complejidad ciclomática

El análisis con `ruff check src` ha detectado un único problema correspondiente a la regla B904, relacionado con el encadenamiento de excepciones en la línea 79 de `servicio_citas.py`.

Resultados de complejidad ciclomática:

| Método | V(G) |
|---|---:|
| `__init__()` | 1 |
| `crear_tablas()` | 3 |
| `reservar()` | 13 |
| `cancelar()` | 5 |
| `historial()` | 2 |
| **Total** | **24** |

**Cálculo manual de la complejidad de cancelar():**

- Puntos de decisión: 4.
- V(G) = 4 + 1 = 5.
- Resultado de Ruff: 5.

**Umbral de complejidad propuesto:** 10.

#### C.3 — Hotspots y bus factor

| Archivo | Cambios | Suma de V(G) | Cambios × V(G) |
|---|---:|---:|---:|
| `src/citas_api/servicio_citas.py` | 10 | 24 | 240 |
| `src/citas_api/main.py` | 3 | 5 | 15 |

**Hotspot principal:** `servicio_citas.py`.

- Puntuación del hotspot: 240.
- Diferencia respecto a `main.py`: 225 puntos.
- Puntuación 16 veces superior a la de `main.py`.

**Distribución de cambios por autor en servicio_citas.py:**

| Autor | Commits | Porcentaje |
|---|---:|---:|
| Marta Ruiz | 8 | 80 % |
| Óscar Lema | 2 | 20 % |
| Total | 10 | 100 % |

**Riesgo asociado al bus factor:**

Marta ha realizado el 80 % de los cambios del archivo más problemático. Esto indica que gran parte del conocimiento puede estar concentrado en una persona. Si deja el proyecto, al resto del equipo le puede costar entender y modificar el servicio. Las revisiones entre compañeros y la documentación ayudan a reducir este riesgo. El porcentaje de commits es un indicador, no una medida exacta del conocimiento.

**Conventional Commits:**

- Commits originales analizados: 15.
- Commits que cumplen Conventional Commits: 4.
- Commits que no cumplen el formato: 11.
- Porcentaje de cumplimiento: 26,67 %.

#### C.4 — Ratio de deuda técnica

Datos obtenidos de SonarQube Cloud:

- Deuda técnica (D): 36 minutos.
- Líneas de código (L): 431.
- Coste estimado de desarrollo por línea: 30 minutos.

Cálculo:

`R = D / (L × 30) × 100`

`R = 36 / (431 × 30) × 100`

`R = 36 / 12930 × 100`

`R = 0,2784 %`

- Ratio redondeado: 0,3 %.
- Ratio de SonarQube Cloud: 0,3 %.
- Calificación de mantenibilidad: A.

**Interpretación del diagnóstico:**

Aunque SonarQube da una A y un ratio de deuda del 0,3 %, el método reservar tiene una complejidad de 13 y depende directamente de la base de datos, las notificaciones y el reloj. Por eso cuesta probarlo y modificarlo de forma aislada. Una buena nota de mantenibilidad no significa que la arquitectura esté bien diseñada.

[Evidencia E5 — Hotspots, bus factor y complejidad ciclomática](evidencias/lab2/E5_20261210T183736Z.txt)

#### C.5 — Diagnóstico de vulnerabilidad

| Campo | Resultado |
|---|---|
| Vulnerabilidad | Inyección SQL |
| Clasificación | CWE-89 |
| Archivo afectado | `src/citas_api/servicio_citas.py` |
| Método afectado | `historial()` |
| Paquete afectado | citas-api |
| Versión afectada | 0.9 |
| Severidad asignada | High |
| CVE | No aplicable |
| Aviso de seguridad | Borrador privado en GitHub |
| Estado de la corrección | Corregida, Parte E, PR #14 |

**Causa de la vulnerabilidad:** construcción de consultas SQL mediante interpolación directa de los datos de entrada, sin utilizar consultas parametrizadas.

**Impacto potencial:** acceso no autorizado a los historiales de citas de otros pacientes y pérdida de confidencialidad de los datos sanitarios.

**Resultado de la comprobación local:**

La revisión del código identificó la vulnerabilidad CWE-89. La prueba de regresión de la Parte E confirmó el problema antes de corregirlo (E7a) y pasó después de la corrección (E7b). No se conserva aquí el resultado exacto de la comprobación inicial de C.5. Se considera de severidad alta por el riesgo para la confidencialidad de los historiales, con un plazo de corrección de 7 días.

**Medida correctiva prevista:** utilizar consultas SQL parametrizadas y verificar la corrección mediante pruebas de seguridad en la Parte E.

---

## Sesión 2 (Partes D a F)

### Parte D — Plan de aseguramiento de la calidad

Se ha elaborado el Plan de ACS v0.1 a partir del diagnóstico
inicial y de las características de ISO/IEC 25010:2023.

Se han establecido requisitos medibles de seguridad, modularidad,
capacidad para ser probado y analizabilidad.

El umbral de complejidad ciclomática se establece en 10.

Se ha documentado la decisión de adoptar una arquitectura
de puertos y adaptadores mediante la ADR-0001.

- [Plan de ACS](quality/PLAN-ACS.md)
- [ADR-0001](adr/0001-puertos-y-adaptadores.md)
- [PR #11](https://github.com/juanmi2109/reservasalud/pull/11)

### Parte E — Red de seguridad

Se ha construido una suite de 32 pruebas de caracterización,
incluyendo particiones de equivalencia, valores límite y
regresión de seguridad.

La vulnerabilidad CWE-89 del historial se ha corregido
mediante consultas SQL parametrizadas.

La prueba de seguridad fallaba antes de la corrección
y pasa después de aplicarla.

- [PR #13](https://github.com/juanmi2109/reservasalud/pull/13)
- [PR #14](https://github.com/juanmi2109/reservasalud/pull/14)
- [E6](evidencias/lab2/E6_20261211T183001Z.txt)
- [E7a](evidencias/lab2/E7a_20261211T181547Z.txt)
- [E7b](evidencias/lab2/E7b_20261211T182954Z.txt)

**Particiones de equivalencia y valores límite:**

| Regla | Clase válida | Clase no válida |
|---|---|---|
| Especialidad | Especialidad conocida | Especialidad desconocida |
| Teléfono | Número válido | Número demasiado corto o con caracteres no válidos |
| Fecha | Fecha futura en día laborable | Fecha pasada o fin de semana |
| Horario | Inicio dentro del horario | Inicio fuera del horario |
| Disponibilidad | Profesional libre | Ningún profesional libre |
| Cancelación | Cita activa con antelación suficiente | Cita inexistente, cancelada, pasada o con antelación insuficiente |

| Límite | Valores de ejemplo | Resultado esperado |
|---|---|---|
| Longitud mínima del teléfono | 8 y 9 dígitos | Rechazado y aceptado |
| Apertura | 07:45 y 08:00 | Rechazado y aceptado |
| Último inicio | 19:30 y 19:45 | Aceptado y rechazado |
| Intervalo de inicio | 10:00 y 10:01 | Aceptado y rechazado |
| Antelación de cancelación | 23 h 59 min, 24 h, 24 h 1 min | Rechazado, aceptado, aceptado |

Estos son ejemplos de diseño de pruebas según las reglas de negocio, suponiendo que las demás condiciones se cumplen. El resultado global de la suite de caracterización está registrado en E6.

### Parte F — Revisión estructural

La revisión propia ha identificado problemas relacionados
con SRP, DIP y Long Method.

Se ha realizado una revisión asistida por IA y una auditoría
de sus observaciones, contrastándolas con el código.

En mi revisión identifiqué tres problemas principales: SRP, DIP y Long Method. La revisión de IA aportó otros problemas, como la dependencia del reloj y el acoplamiento con HTTP. De sus nueve observaciones, ocho se clasificaron como correctas y una como discutible. Esto demuestra que la IA puede ayudar a encontrar problemas, pero hay que contrastar sus comentarios con el código.

La separación de responsabilidades y la inversión de
dependencias se han abordado posteriormente en la Parte G.

- [Revisión estructural](revision-estructural.md)
- [E8](evidencias/lab2/E8_revision-ia.md)
- [PR #15](https://github.com/juanmi2109/reservasalud/pull/15)

## Sesión 3 (Partes G y H)

### Parte G — Refactorización a puertos y adaptadores

#### G.1 a G.6 — Refactorización de la arquitectura

Se ha sustituido el servicio heredado por una arquitectura de puertos y
adaptadores, separando el dominio, los casos de uso, los adaptadores de
infraestructura y la API.

| Paso | Commit | Resultado |
|---|---|---|
| G.2 | `0db635f` | Modelos, reglas y puertos del dominio |
| G.3 | `d1b29d9` | Casos de uso |
| G.4 | `d53b65a` | Adaptadores SQL, SMTP y reloj |
| G.5 | `f8cca36` | Raíz de composición |
| G.6 | `5e840b5` | Eliminación del servicio heredado |

Las 32 pruebas de caracterización siguen pasando después de eliminar
servicio_citas.py.

- [ADR-0001](adr/0001-puertos-y-adaptadores.md)
- [PR de refactorización #17](https://github.com/juanmi2109/reservasalud/pull/17)
- [Evidencia E9](evidencias/lab2/E9_20261212T163938Z.txt)

**Puertos del dominio:**

- RepositorioCitas: permite guardar y consultar citas sin depender directamente de PostgreSQL.
- Notificador: permite enviar avisos sin depender directamente de SMTP.
- Reloj: permite obtener la fecha y hora sin depender directamente del reloj del sistema.

El puerto Reloj es importante porque las reglas de reserva y cancelación dependen del tiempo. Con un reloj fijo podemos repetir una prueba y obtener el mismo resultado. Los casos de uso dependen de los puertos y no de las implementaciones concretas, aplicando DIP.

#### G.7 — Pruebas unitarias con dobles

Se han implementado tres dobles de prueba:

| Doble | Tipo | Responsabilidad |
|---|---|---|
| RepositorioEnMemoria | Fake | Almacenar citas sin PostgreSQL |
| NotificadorEspia | Spy | Registrar notificaciones sin SMTP |
| RelojFijo | Stub | Controlar la fecha y hora |

Se han implementado 13 pruebas unitarias que verifican las reservas,
la disponibilidad, las cancelaciones, el historial y la traducción
de errores de dominio a respuestas HTTP.

Se sigue principalmente la escuela clásica o de Detroit, comprobando
el estado y los resultados de los casos de uso. El espía permite
verificar los efectos externos de las notificaciones.

**Valores límite de la cancelación:**

| Antelación | Resultado esperado | Resultado obtenido |
|---|---|---|
| 24 h y 1 min | Permitida | Correcto |
| 24 h exactas | Permitida | Correcto |
| 23 h y 59 min | Rechazada | Correcto |

Exactamente 24 horas permiten cancelar porque la condición de rechazo
utiliza el operador menor estricto.

#### G.8 — Medición y determinismo

Se han ejecutado cinco veces ambas suites.

| Ejecución | Caracterización (s) | Unitarias (s) |
|---|---:|---:|
| 1 | 6,17 | 0,57 |
| 2 | 4,70 | 0,54 |
| 3 | 4,31 | 0,45 |
| 4 | 6,22 | 0,38 |
| 5 | 5,56 | 0,60 |
| Media total | 5,392 | 0,508 |

Las cinco ejecuciones de cada suite han terminado correctamente.

**Mediciones obtenidas de los informes JUnit XML:**

| Métrica | Caracterización | Unitarias |
|---|---:|---:|
| Número de pruebas | 32 | 13 |
| Tiempo medio acumulado | 4,797 s | 0,025 s |
| Tiempo medio por prueba | 149,9 ms | 2,0 ms |

Los tiempos acumulados de los informes JUnit XML no incluyen toda
la sobrecarga de ejecución de pytest, por lo que son diferentes
de los tiempos totales mostrados en la consola.

**Estimación para una suite de 400 pruebas:**

Datos:

- N = 400 pruebas.
- tc = 149,9 ms por prueba de caracterización.
- tu = 2,0 ms por prueba unitaria.
- f = 0,9.

Suite completamente de caracterización:

Ttodas = N × tc

Ttodas = 400 × 149,9 = 59960 ms = 59,96 s.

Suite con una pirámide del 90 % de pruebas unitarias:

Tpiramide = f × N × tu + (1 - f) × N × tc

Tpiramide = 360 × 2,0 + 40 × 149,9

Tpiramide = 720 + 5996 = 6716 ms = 6,716 s.

Factor de mejora:

59,96 / 6,716 = 8,93.

Ahorro estimado por ejecución:

59,96 - 6,716 = 53,244 s.

**Comprobación de sentido:**

Si la proporción de pruebas unitarias es cero, ambas fórmulas
producen el mismo resultado. Si todas las pruebas son unitarias,
el tiempo estimado es de 0,8 segundos.

El factor obtenido, 8,93, está comprendido entre 1 y 74,95,
que es el cociente entre los tiempos medios por prueba.

**Interpretación y decisión:**

Una pirámide de pruebas permite reducir considerablemente el tiempo
de ejecución estimado y obtener retroalimentación más rápida.

Se mantiene la caracterización para verificar la integración real
y se priorizan las pruebas unitarias para comprobar las reglas
de negocio de forma aislada.

El requisito RC-3 se ha concretado en un mínimo de 10 pruebas
unitarias sin Docker, ejecutadas en menos de 2 segundos y con
un 100 % de éxito.

Este objetivo se ha establecido después de realizar las mediciones.
La evidencia E10b demuestra que el resultado actual lo satisface:
13 pruebas superadas en 0,42 segundos sin contenedores en ejecución.

La prueba de las 24 horas es determinista porque utiliza un reloj
inyectado cuya fecha puede controlarse. El resultado no depende
de la fecha ni de la hora real del sistema.

**Evidencias:**

- [E10a — Medición de las suites](evidencias/lab2/E10a_20261212T172112Z.txt)
- [E10b — Pruebas unitarias sin Docker](evidencias/lab2/E10b_20261212T172315Z.txt)

### Parte H — Arquitectura verificable

#### H.1 — Contratos de arquitectura

Herramienta utilizada: import-linter 2.17.

Se han definido tres contratos en pyproject.toml.

| Contrato | Resultado inicial |
|---|---|
| Arquitectura por capas | KEPT |
| Independencia del dominio | KEPT |
| Independencia de los casos de uso | KEPT |

El análisis inicial ha comprobado 24 archivos y 32 dependencias.

Resultado: 3 contratos cumplidos y 0 rotos.

Commit de configuración: `d6e540f`.

#### H.2 — Prueba de fuego

Se han introducido temporalmente dos importaciones prohibidas
en dominio/modelos.py: smtplib y sqlalchemy.

| Contrato | Prueba de fuego | Tras restaurar |
|---|---|---|
| Arquitectura por capas | KEPT | KEPT |
| Independencia del dominio | BROKEN | KEPT |
| Independencia de los casos de uso | BROKEN | KEPT |
| Código de salida | 1 | 0 |

Las importaciones temporales se han eliminado mediante git restore.

**¿Por qué se rompe también el contrato de los casos de uso
si no se ha modificado aplicacion/?**

Porque aplicacion.citas importa dominio.modelos y este módulo
importa smtplib y sqlalchemy.

Aunque aplicación no importa directamente estas tecnologías,
existe una dependencia transitiva a través del dominio.

Import-linter analiza el grafo completo de dependencias y
detecta estas infracciones indirectas.

**Relación con el requisito RC-2:**

El plan de ACS establece que no debe haber contratos de
arquitectura rotos en main.

Los tres contratos se cumplieron en la rama de trabajo y posteriormente se verificaron en main. En la Parte I se integraron en pre-commit y en el pipeline.

**Evidencias:**

- [E11a — Prueba de fuego](evidencias/lab2/E11a_20261212T182021Z.txt)
- [E11b — Contratos cumplidos](evidencias/lab2/E11b_20261212T182358Z.txt)

#### H.3 — ADR-0002

Se ha documentado la decisión de convertir la arquitectura
en contratos ejecutables mediante import-linter.

Se han considerado la revisión manual y la implementación
de un analizador propio mediante ast.

Se acepta el riesgo de introducir excepciones injustificadas
mediante ignore_imports, estableciendo que cualquier excepción
debe documentarse mediante una ADR y someterse a revisión.

- [ADR-0002 — Arquitectura como prueba](adr/0002-arquitectura-como-prueba.md)

## Sesión 4 (Partes I y J)

### Parte I — Implantación de los quality gates

#### I.1 — G0: pre-commit

Se ha configurado pre-commit con diez hooks para comprobar
el formato, el estilo, los secretos y los contratos de arquitectura.

Resultado de la ejecución completa: diez hooks superados.

#### I.2 — G2: SonarQube Cloud

Se ha desactivado el análisis automático de SonarQube Cloud
para integrarlo en GitHub Actions con informes de cobertura.

SONAR_TOKEN se almacena como secreto de GitHub Actions.

La clave pública del proyecto provocó un falso positivo de
Gitleaks. Se ha trasladado a la variable SONAR_PROJECT_KEY
de GitHub Actions, sin desactivar ninguna regla de seguridad.

#### I.3 — G1: integración continua

Se ha configurado el workflow Calidad con cuatro checks:

- G1: Build, estilo, arquitectura y pruebas.
- G1: SAST mediante Semgrep.
- G1: SCA mediante Trivy.
- G2: SonarQube Cloud.

Se ha incorporado una regla propia de Semgrep para prevenir
la construcción insegura de consultas SQL.

#### I.4 — Gestión de vulnerabilidades

El primer pipeline del PR #20 ha fallado por cuatro
vulnerabilidades altas de python-multipart y tres hallazgos
de Semgrep en el adaptador SQL.

Se ha eliminado python-multipart porque no era utilizada
por la aplicación.

Se ha documentado esta decisión mediante la ADR-0003.

Las consultas del adaptador SQL se han expresado mediante
literales fijos y parámetros con nombre.

El segundo pipeline ha superado los cuatro checks.

- [ADR-0003](adr/0003-eliminar-python-multipart.md)
- [PR #20](https://github.com/juanmi2109/reservasalud/pull/20)
- [E13a](evidencias/lab2/E13a_20261213T112933Z.txt)
- [E13b](evidencias/lab2/E13b_20261213T114556Z.txt)

**Diferencia entre Dependabot y Trivy:**

Dependabot vigila las dependencias del repositorio y puede proponer actualizaciones mediante PR. Trivy analiza las dependencias durante el pipeline y bloquea el check cuando encuentra vulnerabilidades que superan el umbral configurado. Son complementarios: uno ayuda a detectar y actualizar dependencias y el otro evita que determinados problemas lleguen a main.

#### Incidencia posterior a la fusión del PR #20

El análisis de main ha detectado una vulnerabilidad bloqueante
por credenciales predeterminadas de PostgreSQL en app.py.

Se ha eliminado la URL predeterminada del código de aplicación.
DATABASE_URL pasa a ser una variable de entorno obligatoria.

La corrección ha superado 45 pruebas, los tres contratos de
arquitectura, los diez hooks de pre-commit y los cuatro checks
del pipeline del PR #21.

El endpoint /salud devuelve HTTP 200.

La configuración de desarrollo y pruebas conserva las
credenciales de ejemplo propias del entorno de laboratorio.

- [PR #21](https://github.com/juanmi2109/reservasalud/pull/21)

El PR #21 ha sido aprobado por Samubrr y fusionado.
La ejecución 49138717897 sobre main ha superado los cuatro checks.

- [Pipeline de main](https://github.com/juanmi2109/reservasalud/actions/runs/49138717897)

#### I.5 — G3: revisión y protección de main

Se ha configurado CODEOWNERS con los propietarios del código.

Ruleset 28508483 activo, sin excepciones, con una aprobación
obligatoria, revisión de propietarios del código, resolución de
conversaciones y cuatro checks obligatorios.

La protección se ha verificado mediante el PR temporal #23.

#### I.6 — Pruebas de fuego

| Evidencia | Resultado |
|---|---|
| E12a | Gitleaks detecta un secreto sintético y bloquea la operación |
| E12b | Import-linter detecta importaciones prohibidas |
| E14a | Semgrep bloquea el análisis mediante la regla propia |
| E14b | GitHub rechaza la fusión sin aprobación, código 1 |
| E14c | BLOCKED y REVIEW_REQUIRED |

El primer ejemplo sintético de Semgrep no produjo hallazgos.
Se ajustó el ejemplo sin modificar la regla ni el pipeline.
La segunda ejecución detectó la infracción.

E14a conserva el código de salida de la consulta del pipeline,
aunque el análisis de Semgrep terminó con código 1.

Los PR temporales #22 y #23 se cerraron sin fusionar.

- [PR #22](https://github.com/juanmi2109/reservasalud/pull/22)
- [PR #23](https://github.com/juanmi2109/reservasalud/pull/23)
- [Índice de evidencias](evidencias/lab2/INDICE.md)

### Parte J — Revisión final y release

#### J.1 — Métricas de la versión candidata

| Métrica | Resultado |
|---|---:|
| Complejidad ciclomática máxima | 8 |
| Umbral de complejidad | 10 |
| Pruebas de caracterización | 32 |
| Pruebas unitarias | 13 |
| Pruebas totales superadas | 45 |
| Cobertura local con ramas | 98 % |
| Tiempo total con cobertura | 7,45 s |
| Contratos de arquitectura cumplidos | 3 |
| Contratos rotos | 0 |
| Hooks de pre-commit superados | 10 |

La complejidad máxima ha disminuido de 13 a 8, lo que supone
una reducción del 38,46 %.

La función con mayor complejidad es validar_solicitud().

El verificador devuelve 31 OK y 1 FALTA, correspondiente
exclusivamente a E15, que se genera después de publicar la Release.

SonarQube Cloud confirma sobre main:

- Ratio de deuda técnica: 0,0 %.
- Deuda técnica: 0 minutos.
- Calificación de mantenibilidad: A.
- Problemas de mantenibilidad: 0.
- Quality Gate superado.

#### J.2 — Release v1.0.0

Release v1.0.0 publicada con el paquete de evidencias y su suma SHA-256. Evidencia E15 registrada.
