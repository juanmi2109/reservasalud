# Plan de ACS · ReservaSalud · v0.1

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 0.0 | — | — | Plantilla vacía |
| 0.1 | 2026-12-11 | E026 | Diagnóstico inicial y planificación de la calidad |
| 0.1 (cierre) | 2026-12-13 | E026 | Implantación de los quality gates, actualización de métricas y cierre del Lab 2 |

## 1. Propósito, alcance y contexto · Lab 2

**Producto:** ReservaSalud, servicio `citas-api`.

El objetivo de este plan es establecer unos requisitos de calidad medibles y definir las herramientas y procedimientos necesarios para comprobar que se cumplen durante el desarrollo de ReservaSalud.

**Tecnologías:**

- Python 3.12.
- FastAPI.
- PostgreSQL.
- SMTP mediante Mailpit.
- Docker Compose.
- GitHub Actions y SonarQube Cloud.

**Funcionalidades:**

- Reserva de citas médicas.
- Cancelación de citas.
- Consulta del historial.
- Envío de notificaciones.

**Características prioritarias de ISO/IEC 25010:2023:**

- Seguridad.
- Fiabilidad.
- Capacidad de interacción.
- Mantenibilidad.

La seguridad es especialmente importante porque la aplicación gestiona información relacionada con pacientes y citas médicas.

También se considera prioritaria la mantenibilidad, debido a los problemas de acoplamiento y complejidad encontrados durante el diagnóstico inicial.

### Requisitos de calidad

| ID | Característica y subcaracterística | Requisito medible | Herramienta o evidencia |
|---|---|---|---|
| RC-1 | Seguridad · Confidencialidad | 0 vulnerabilidades altas o críticas abiertas más allá del plazo establecido | Semgrep, Trivy y SonarQube Cloud |
| RC-2 | Mantenibilidad · Modularidad | 0 contratos de arquitectura rotos en main | import-linter |
| RC-3 | Mantenibilidad · Capacidad para ser probado | Al menos 10 pruebas unitarias ejecutables sin Docker en menos de 2 segundos y con un 100 % de éxito | pytest |
| RC-4 | Fiabilidad · Disponibilidad | Pendiente de definir el SLO en el Lab 5 | Monitorización |
| RC-5 | Mantenibilidad · Analizabilidad | V(G) máxima de 10 por función o método | Ruff |

## 2. Marco normativo · Lab 2

| Normativa | Aspecto que debe evaluarse | Aplicabilidad preliminar |
|---|---|---|
| RGPD | Protección de datos personales y sanitarios | Aplicable si se utilizan datos personales reales |
| CRA | Seguridad de productos con elementos digitales | Depende de la comercialización y características del producto |
| NIS2 | Seguridad de redes y sistemas de información | Depende del sector, tamaño y naturaleza de la organización |
| ENS | Seguridad de los sistemas de información del sector público | Aplicable si el servicio está dentro de su ámbito |
| AI Act | Clasificación del riesgo de la funcionalidad de sugerencia de huecos | Riesgo previsiblemente mínimo si solo realiza tareas administrativas de planificación |

### Medidas y justificación de aplicabilidad

**RGPD**

ReservaSalud gestiona nombres, teléfonos e información relacionada con citas médicas. En un entorno real, estos datos deben protegerse para evitar accesos no autorizados y garantizar la confidencialidad de los pacientes.

Durante el laboratorio se utilizan exclusivamente datos ficticios.

Las principales medidas propuestas son limitar el acceso a los datos, evitar almacenar información innecesaria, utilizar consultas parametrizadas y mantener las credenciales fuera del código de aplicación.

**CRA**

El Reglamento de Ciberresiliencia establece requisitos de seguridad para determinados productos con elementos digitales.

Aunque ReservaSalud es un proyecto académico, se considera conveniente aplicar medidas relacionadas con la seguridad desde el diseño, la gestión de vulnerabilidades y el mantenimiento de las dependencias.

Su aplicabilidad legal definitiva dependerá de cómo se distribuya y comercialice el producto.

**NIS2**

ReservaSalud está relacionado con el sector sanitario, por lo que NIS2 podría resultar aplicable a la organización que utilizase el servicio.

No obstante, no se puede afirmar que sea directamente aplicable al proyecto académico sin conocer las características de dicha organización.

Las medidas relacionadas con la gestión de riesgos, la prevención de incidentes y la seguridad de las dependencias son relevantes para el proyecto.

**ENS**

El Esquema Nacional de Seguridad podría resultar aplicable si ReservaSalud se utilizase para prestar servicios dentro de su ámbito, por ejemplo, en determinados sistemas de información de una administración pública.

En el laboratorio no se ha establecido este contexto de despliegue.

**AI Act**

La futura funcionalidad de sugerencia de huecos tendría previsiblemente un riesgo mínimo si únicamente recomienda horarios disponibles y no realiza diagnósticos, decisiones clínicas ni priorizaciones médicas.

Esta clasificación es provisional y deberá revisarse cuando se conozca el funcionamiento definitivo de dicha funcionalidad.

### Conclusión del marco normativo

La protección de los datos personales y la seguridad del software son los aspectos más importantes para ReservaSalud.

Durante el Lab 2 se han implantado medidas técnicas relacionadas con la prevención de vulnerabilidades, la protección de credenciales, la revisión de cambios y la trazabilidad.

La evaluación normativa es preliminar y deberá ajustarse al contexto real de despliegue y a las conclusiones de la Práctica 2.

## 3. Organización y roles · Lab 2

| Rol | Identificación |
|---|---|
| Autor y desarrollador | E026 |
| Revisor asignado | Samubrr |
| Tech Lead | Profesor de la asignatura |

### Matriz RACI

- R: responsable de ejecutar.
- A: responsable último de aprobar.
- C: consultado.
- I: informado.

| Actividad | Autor | Revisor | Tech Lead |
|---|---|---|---|
| Desarrollo | R/A | C | I |
| Elaboración de pruebas | R/A | C | I |
| Revisión de Pull Requests | C | R/A | I |
| Gestión de vulnerabilidades | R | C | A |
| Aprobación del plan de ACS | R | C | A |

**CODEOWNERS:** configurado en `.github/CODEOWNERS`.

La protección mediante G3 está activa y verificada mediante E14b y E14c.

La revisión entre compañeros permite detectar problemas antes de incorporar cambios a main y repartir el conocimiento del proyecto entre varias personas.

## 4. Objetivos de calidad (SLI, SLO y presupuesto de error) · Lab 5

Pendiente de completar en el Lab 5.

## 5. Estándares y Definition of Done · Lab 2

### Lista de comprobación de un Pull Request

- [ ] Título y commits con Conventional Commits.
- [ ] Issue asociado o justificación cuando no sea necesario.
- [ ] Plantilla de Pull Request completada.
- [ ] Código revisado.
- [ ] Pruebas de caracterización superadas.
- [ ] Quality Gates aplicables en verde.
- [ ] Documentación actualizada.
- [ ] Evidencias incorporadas.
- [ ] Cumplimiento de las normas de uso responsable de IA.

Un cambio se considera terminado cuando cumple los requisitos aplicables, supera las comprobaciones automáticas y recibe la aprobación necesaria antes de incorporarse a main.

Esta lista debe utilizarse en cada Pull Request.

## 6. Estrategia de pruebas · Lab 2 (inicio) y Lab 3

| Tipo de prueba | Herramienta | Estado |
|---|---|---|
| Caracterización | pytest | Implementado, Parte E |
| Partición de equivalencia | pytest | Implementado, Parte E |
| Valores límite | pytest | Implementado, Parte E |
| Regresión de seguridad | pytest | Implementado, Parte E |
| Pruebas unitarias con dobles | pytest | Implementado, Parte G |
| Contratos de arquitectura | import-linter | Implementado, Parte H |
| Cobertura | pytest-cov | Implementado, Parte I |
| Mutación | Pendiente | Lab 3 |

**Datos de prueba:** exclusivamente ficticios.

### Estrategia de pirámide de pruebas

Se priorizarán las pruebas unitarias aisladas y deterministas, manteniendo pruebas de integración y caracterización para verificar la infraestructura real.

Las pruebas de extremo a extremo se reservarán para los flujos críticos.

Actualmente existen 13 pruebas unitarias y 32 de caracterización.

Como objetivo de evolución se propone una proporción del 90 % de pruebas unitarias, cuya mejora temporal estimada se documenta en E10a.

Con los tiempos medidos durante el laboratorio, una suite de 400 pruebas de caracterización tardaría aproximadamente 59,96 segundos.

Si el 90 % de las pruebas fueran unitarias, el tiempo estimado sería de 6,716 segundos, lo que supone una mejora de 8,93 veces.

Por tanto, interesa comprobar la mayor parte de las reglas de negocio mediante pruebas unitarias y utilizar las pruebas de integración para verificar la comunicación con los componentes externos.

### Dobles de prueba

| Doble | Tipo | Objetivo |
|---|---|---|
| RepositorioEnMemoria | Fake | Probar la persistencia sin PostgreSQL |
| NotificadorEspia | Spy | Comprobar las notificaciones sin SMTP |
| RelojFijo | Stub | Controlar la fecha y hora de las pruebas |

El uso de estos dobles permite ejecutar las pruebas unitarias sin Docker y evita que los resultados dependan de servicios externos o de la hora real del sistema.

## 7. Quality Gates · Lab 2 (G0–G3), Lab 3 (G5), Lab 4 (G4), Lab 5 (G6)

| Gate | Criterio | Umbral | Acción hard/soft | Responsable | Evidencia | Estado |
|---|---|---|---|---|---|---|
| G0 | Ruff, Gitleaks, import-linter y hooks básicos | Todos los hooks correctos | Hard | Autor | .pre-commit-config.yaml; E12a y E12b | Implantado |
| G1 | Build, Ruff, arquitectura, pytest, Semgrep y Trivy | Pruebas en verde, 0 contratos rotos y sin hallazgos bloqueantes | Hard | Autor | calidad.yml; E13a, E13b y E14a | Implantado |
| G2 | Quality Gate de SonarQube Cloud | Sonar way superado | Hard | Autor | E13b; PR #21; check G2 | Implantado |
| G3 | Revisión y protección de main | Una aprobación independiente y checks obligatorios en verde | Hard | Revisor | CODEOWNERS; E14b y E14c | Implantado |
| G4 | Según Tema 3 | Pendiente | Pendiente | Pendiente | Pendiente | Planificado, Lab 4 |
| G5 | Según Tema 3 | Pendiente | Pendiente | Pendiente | Pendiente | Planificado, Lab 3 |
| G6 | Según Tema 3 | Pendiente | Pendiente | Pendiente | Pendiente | Planificado, Lab 5 |

### Justificación de los quality gates

G0 permite detectar problemas antes de realizar un commit, evitando que errores de formato, secretos o dependencias incorrectas lleguen al repositorio.

G1 comprueba automáticamente que la aplicación funciona, que las pruebas pasan y que no existen hallazgos bloqueantes en los análisis de seguridad configurados.

G2 comprueba la calidad del código mediante SonarQube Cloud.

G3 garantiza que los cambios no puedan incorporarse a main sin una revisión independiente y sin superar las comprobaciones obligatorias.

Los cuatro gates se han configurado como hard porque un incumplimiento debe impedir que el cambio continúe por el proceso correspondiente.

Las pruebas de fuego realizadas durante la Parte I demuestran que los mecanismos de bloqueo funcionan.

## 8. Seguridad y cadena de suministro · Lab 2 y Lab 4

### Controles de seguridad

| Control | Herramienta | Estado |
|---|---|---|
| SAST | SonarQube Cloud | Integrado en GitHub Actions |
| SAST | Semgrep | Implantado en G1 |
| SCA | Dependabot | Activo |
| SCA | Trivy | Implantado en G1 |
| Detección de secretos | Gitleaks y pre-commit | Implantado en G0 |
| Protección de ramas | GitHub Rulesets | Ruleset activo y verificado mediante E14b y E14c |
| Gestión de vulnerabilidades | GitHub Security Advisories | Aviso privado creado durante el diagnóstico |

### Plazos de corrección

| Severidad | Plazo máximo |
|---|---|
| Crítica | 48 horas |
| Alta | 7 días |
| Media | 30 días (propuesta provisional) |
| Baja | 90 días (propuesta provisional) |

Los plazos para vulnerabilidades medias y bajas deberán contrastarse con lo establecido en el Tema 3.

Las vulnerabilidades deben analizarse teniendo en cuenta su severidad, su impacto y las características del proyecto.

### Vulnerabilidad identificada

- Clasificación: CWE-89.
- Severidad preliminar: alta.
- Versión afectada: 0.9.
- Estado: corregida mediante consultas parametrizadas.
- Corrección y prueba de regresión: Parte E, PR #14 y evidencias E7a/E7b.

La vulnerabilidad afectaba al método historial() del servicio original.

El problema podía comprometer la confidencialidad de la información de los pacientes.

Se ha corregido utilizando consultas parametrizadas y se ha añadido una prueba de regresión para evitar que vuelva a aparecer.

También se ha incorporado una regla propia de Semgrep relacionada con la construcción insegura de consultas SQL.

### Vulnerabilidades en dependencias

Durante la primera ejecución del pipeline se detectaron cuatro vulnerabilidades altas relacionadas con python-multipart.

Como esta dependencia no era utilizada por la aplicación, se decidió eliminarla en lugar de actualizarla.

La decisión está documentada en la ADR-0003.

Después de eliminar la dependencia, Trivy dejó de detectar los hallazgos bloqueantes que habían provocado el fallo del pipeline.

### Gestión de credenciales

SonarQube Cloud detectó una credencial predeterminada de PostgreSQL dentro del código de aplicación.

El problema se corrigió en el PR #21, haciendo que DATABASE_URL se proporcione mediante una variable de entorno.

Los secretos utilizados por GitHub Actions se almacenan mediante el mecanismo de secretos del repositorio.

Las credenciales de ejemplo del entorno local están destinadas exclusivamente al desarrollo y las pruebas.

### Diferencia entre Dependabot y Trivy

Dependabot permite detectar dependencias vulnerables y proponer actualizaciones mediante Pull Requests.

Trivy realiza un análisis de las dependencias durante la integración continua y bloquea el pipeline cuando encuentra vulnerabilidades que incumplen los criterios configurados.

Las dos herramientas son complementarias, ya que una facilita el mantenimiento de las dependencias y la otra permite aplicar automáticamente los requisitos de seguridad.

## 9. Despliegue y gestión de cambios · Lab 4

Pendiente de completar en el Lab 4.

## 10. Observabilidad e incidentes · Lab 5

Pendiente de completar en el Lab 5.

## 11. Fiabilidad y resiliencia · Lab 5

Pendiente de completar en el Lab 5.

## 12. Métricas e informes · Lab 2 (línea base) y Lab 5

### Comparación de calidad

| Métrica | Línea base v0.9 | v1.0.0 |
|---|---:|---:|
| Líneas de código | 431 | No registrado |
| Maintainability Rating | A | A |
| Maintainability Issues (Summary) | 0 | 0 |
| Reliability Issues | 18 | No registrado |
| Security Issues | 7 | No registrado |
| Security Hotspots | 0 | No registrado |
| Deuda técnica (minutos) | 36 | 0 |
| Ratio de deuda técnica | 0,3 % | 0,0 % |
| Duplicación | 0,0 % | No registrado en código global |
| V(G) máxima | 13 | 8 |
| V(G) de cancelar() / comprobar_cancelable() | 5 | 4 en la validación de dominio |
| V(G) acumulada de ServicioCitas | 24 | No aplicable: clase eliminada |
| Hotspot de servicio_citas.py | 240 | No aplicable: archivo eliminado |
| Hotspot de main.py | 15 | No medido nuevamente |
| Concentración de cambios del autor principal | 80 % | No medido nuevamente |
| Conventional Commits originales | 26,67 % | No aplicable al historial original |
| Hallazgos de Ruff | 1 | 0 |
| Cobertura | No disponible | 98 % (pytest-cov con ramas) |
| Número de pruebas unitarias | 0 | 13 |
| Número de pruebas de caracterización | 0 | 32 |
| Número total de pruebas | 0 | 45 |
| Contratos de arquitectura | No disponible | 3 cumplidos, 0 rotos |
| Tiempo de ejecución de pruebas | No disponible | 7,45 s con cobertura |
| Tiempo de pruebas unitarias sin Docker | No disponible | 0,42 s (E10b) |
| Vulnerabilidades altas detectadas por Trivy | No medido | 0 bloqueantes según E13b |
| Quality Gate de SonarQube Cloud | Not computed | Superado |

### Interpretación de los resultados

La complejidad ciclomática máxima se ha reducido de 13 a 8.

Porcentaje de reducción:

(13 - 8) / 13 × 100 = 38,46 %.

El resultado se encuentra por debajo del umbral de 10 establecido en el requisito RC-5.

La deuda técnica registrada por SonarQube Cloud ha pasado de 36 minutos a 0 minutos.

El ratio de deuda técnica también se ha reducido del 0,3 % al 0,0 %.

Aunque la versión original ya tenía una calificación de mantenibilidad A, presentaba problemas de arquitectura que dificultaban las pruebas y el mantenimiento.

Por este motivo, considero que no es suficiente utilizar únicamente las métricas de SonarQube Cloud. También es necesario analizar la complejidad, las dependencias y la estructura del código.

La incorporación de 45 pruebas y tres contratos de arquitectura permite comprobar automáticamente que el comportamiento y las restricciones arquitectónicas se mantienen.

### Evaluación de los requisitos de calidad

| Requisito | Resultado | Estado |
|---|---|---|
| RC-1 | Vulnerabilidad CWE-89 corregida y análisis de seguridad sin hallazgos bloqueantes en el pipeline final | Controles implantados; requiere seguimiento de los plazos |
| RC-2 | 3 contratos cumplidos y 0 rotos | Cumplido |
| RC-3 | 13 pruebas unitarias superadas sin Docker en 0,42 s | Cumplido |
| RC-4 | Pendiente de definir el SLO | Pendiente, Lab 5 |
| RC-5 | Complejidad máxima de 8 frente al umbral de 10 | Cumplido en la medición final |

### Evidencias de referencia

- [E1 — Versiones del entorno](../evidencias/lab2/E1_20261202T200343Z.txt)
- [E2 — Protección de main](../evidencias/lab2/E2_20261202T200357Z.txt)
- [E2b — Ruleset activo](../evidencias/lab2/E2b_20261202T201443Z.txt)
- [E3 — Funcionamiento de ReservaSalud](../evidencias/lab2/E3_20261209T165354Z.txt)
- [E4 — Línea base de SonarQube Cloud](../evidencias/lab2/E4_20261210T173311Z.txt)
- [E5 — Hotspots, bus factor y complejidad](../evidencias/lab2/E5_20261210T183736Z.txt)
- [E6 — Pruebas de caracterización](../evidencias/lab2/E6_20261211T183001Z.txt)
- [E7a — Regresión de seguridad antes de la corrección](../evidencias/lab2/E7a_20261211T181547Z.txt)
- [E7b — Regresión de seguridad después de la corrección](../evidencias/lab2/E7b_20261211T182954Z.txt)
- [E9 — Caracterización después de la refactorización](../evidencias/lab2/E9_20261212T163938Z.txt)
- [E10a — Medición de las suites](../evidencias/lab2/E10a_20261212T172112Z.txt)
- [E10b — Pruebas unitarias sin Docker](../evidencias/lab2/E10b_20261212T172315Z.txt)
- [E11b — Contratos de arquitectura cumplidos](../evidencias/lab2/E11b_20261212T182358Z.txt)
- [E13b — Pipeline correcto](../evidencias/lab2/E13b_20261213T114556Z.txt)
- [Índice completo de evidencias](../evidencias/lab2/INDICE.md)
- [Release v1.0.0](https://github.com/juanmi2109/reservasalud/releases/tag/v1.0.0)

## 13. Riesgos · Lab 2

| ID | Riesgo identificado | Probabilidad | Impacto | Mitigación |
|---|---|---|---|---|
| R-01 | Inyección SQL | Media | Alto | Consultas parametrizadas, regresión y Semgrep |
| R-02 | Regresiones durante la refactorización | Media | Alto | Caracterización, pruebas unitarias y CI |
| R-03 | Concentración del conocimiento en un desarrollador | Alta | Alto | Revisión cruzada, ADR y documentación |
| R-04 | Acoplamiento a PostgreSQL, SMTP y reloj | Media | Alto | Puertos, adaptadores, dobles y contratos de arquitectura |
| R-05 | Dependencias con vulnerabilidades conocidas | Alta | Alto | Dependabot, Trivy y plazos de corrección |
| R-06 | Exposición de credenciales | Media | Alto | Variables de entorno, secretos de GitHub y Gitleaks |
| R-07 | Regla incorrecta de solapamiento de citas | Media | Alto | Issue #12 y futura corrección mediante pruebas de regresión |

### Seguimiento de riesgos

Los riesgos relacionados con la inyección SQL, las dependencias externas y las credenciales se han reducido mediante las medidas implantadas durante el laboratorio.

Las pruebas de caracterización permiten reducir el riesgo de modificar accidentalmente el comportamiento de la aplicación.

El riesgo de concentración del conocimiento se aborda mediante la revisión entre compañeros y la documentación de las decisiones arquitectónicas.

La regla de solapamiento de citas sigue siendo una mejora pendiente. No se ha modificado durante la refactorización porque el objetivo era conservar el comportamiento existente.

La existencia de controles no significa que los riesgos desaparezcan completamente, por lo que deben revisarse durante los siguientes laboratorios.

## 14. Mejora continua y revisión · Lab 2

**Control de versiones:** Git y GitHub.

**Historial de modificaciones:** Pull Requests.

**Frecuencia de revisión:** al finalizar cada laboratorio y ante cambios relevantes de arquitectura o seguridad.

**Responsable de aprobación:** Tech Lead, con revisión previa del equipo.

### Evolución prevista

| Versión | Laboratorio | Estado |
|---|---|---|
| v0.1 | Lab 2 | Elaborado y actualizado al cierre del laboratorio |
| Posteriores | Labs 3, 4 y 5 | Planificado |

### Conclusión del Lab 2

Durante el Lab 2 se ha realizado un diagnóstico de la calidad del código original y se han establecido requisitos medibles para mejorar la seguridad, la mantenibilidad y la capacidad de realizar pruebas.

Se ha corregido la vulnerabilidad identificada, se ha refactorizado la aplicación mediante una arquitectura de puertos y adaptadores y se han incorporado pruebas unitarias que no necesitan Docker.

También se han implantado los quality gates G0, G1, G2 y G3, que permiten comprobar automáticamente diferentes aspectos de calidad antes de incorporar cambios a main.

La versión v1.0.0 constituye la base para continuar con los siguientes laboratorios.

El plan de ACS se seguirá actualizando conforme se incorporen nuevas pruebas, mecanismos de despliegue, monitorización y requisitos de fiabilidad.
