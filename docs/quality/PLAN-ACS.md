# Plan de ACS · ReservaSalud · v0.1

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 0.0 | — | — | Plantilla vacía |
| 0.1 | 2026-12-11 | E026 | Diagnóstico inicial y planificación de la calidad |

## 1. Propósito, alcance y contexto · Lab 2

**Producto:** ReservaSalud, servicio `citas-api`.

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

### Requisitos de calidad

| ID | Característica y subcaracterística | Requisito medible | Herramienta o evidencia |
|---|---|---|---|
| RC-1 | Seguridad · Confidencialidad | 0 vulnerabilidades altas o críticas abiertas más allá del plazo establecido | Semgrep, Trivy y SonarQube Cloud |
| RC-2 | Mantenibilidad · Modularidad | 0 contratos de arquitectura rotos en main | import-linter |
| RC-3 | Mantenibilidad · Capacidad para ser probado | Al menos 10 pruebas unitarias ejecutables sin Docker en menos de 2 segundos y con un 100 % de éxito | pytest |
| RC-4 | Fiabilidad · Disponibilidad | [Definir SLO para el Lab 5] | Monitorización |
| RC-5 | Mantenibilidad · Analizabilidad | [Definir umbral de complejidad ciclomática] | Ruff |

## 2. Marco normativo · Lab 2

| Normativa | Aspecto que debe evaluarse |
|---|---|
| RGPD | Protección de datos personales y sanitarios |
| CRA | Seguridad de productos con elementos digitales y aplicabilidad al servicio |
| NIS2 | Aplicabilidad según el sector, tamaño y naturaleza de la organización |
| ENS | Aplicabilidad en caso de prestar servicios sujetos al esquema |
| AI Act | Clasificación del riesgo de la funcionalidad de sugerencia de huecos |

**Medidas y justificación de aplicabilidad:**

[Completar según las conclusiones de la Práctica 2 y el contexto de ReservaSalud.]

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
| Desarrollo | | | |
| Elaboración de pruebas | | | |
| Revisión de Pull Requests | | | |
| Gestión de vulnerabilidades | | | |
| Aprobación del plan de ACS | | | |

**CODEOWNERS:** pendiente de implantación en la Parte I.

## 4. Objetivos de calidad (SLI, SLO y presupuesto de error) · Lab 5

Pendiente de completar en el Lab 5.

## 5. Estándares y Definition of Done · Lab 2

### Lista de comprobación de un Pull Request

- [ ] Título y commits con Conventional Commits.
- [ ] Issue asociado.
- [ ] Plantilla de Pull Request completada.
- [ ] Código revisado.
- [ ] Pruebas de caracterización superadas.
- [ ] Quality Gates aplicables en verde.
- [ ] Documentación actualizada.
- [ ] Evidencias incorporadas.
- [ ] Cumplimiento de las normas de uso responsable de IA.

## 6. Estrategia de pruebas · Lab 2 (inicio) y Lab 3

| Tipo de prueba | Herramienta | Estado |
|---|---|---|
| Caracterización | pytest | Planificado, Parte E |
| Partición de equivalencia | pytest | Planificado, Parte E |
| Valores límite | pytest | Planificado, Parte E |
| Regresión de seguridad | pytest | Planificado, Parte E |
| Pruebas unitarias con dobles | pytest | Implementado, Parte G |
| Contratos de arquitectura | import-linter | Planificado, Parte H |
| Cobertura | pytest-cov | Pendiente |
| Mutación | Pendiente | Lab 3 |

**Datos de prueba:** exclusivamente ficticios.

**Estrategia de pirámide de pruebas:**

[Explicar la distribución deseada de pruebas unitarias, integración y extremo a extremo.]

## 7. Quality Gates · Lab 2 (G0–G3), Lab 3 (G5), Lab 4 (G4), Lab 5 (G6)

| Gate | Criterio | Umbral | Acción hard/soft | Responsable | Evidencia | Estado |
|---|---|---|---|---|---|---|
| G0 | Comprobaciones locales antes del commit | | | | | En implantación |
| G1 | Comprobaciones automáticas en CI | | | | | En implantación |
| G2 | Quality Gate de SonarQube Cloud | | | | | En implantación |
| G3 | Revisión y protección de main | | | | | En implantación |
| G4 | Según Tema 3 | | | | | Planificado, Lab 4 |
| G5 | Según Tema 3 | | | | | Planificado, Lab 3 |
| G6 | Según Tema 3 | | | | | Planificado, Lab 5 |

## 8. Seguridad y cadena de suministro · Lab 2 y Lab 4

### Controles de seguridad

| Control | Herramienta | Estado |
|---|---|---|
| SAST | SonarQube Cloud | Análisis automático activo |
| SAST | Semgrep | Planificado |
| SCA | Dependabot | Activo |
| SCA | Trivy | Planificado |
| Detección de secretos | pre-commit | Planificado |
| Protección de ramas | GitHub Rulesets | Activa |
| Gestión de vulnerabilidades | GitHub Security Advisories | Borrador privado creado |

### Plazos de corrección

| Severidad | Plazo máximo |
|---|---|
| Crítica | 48 horas |
| Alta | 7 días |
| Media | [Consultar Tema 3] |
| Baja | [Consultar Tema 3] |

### Vulnerabilidad identificada

- Clasificación: CWE-89.
- Severidad preliminar: alta.
- Versión afectada: 0.9.
- Estado: pendiente de corrección.
- Corrección y prueba de regresión: Parte E.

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
| Líneas de código | 431 | |
| Maintainability Rating | A | |
| Maintainability Issues (Summary) | 0 | |
| Reliability Issues | 18 | |
| Security Issues | 7 | |
| Security Hotspots | 0 | |
| Deuda técnica (minutos) | 36 | |
| Ratio de deuda técnica | 0,3 % | |
| Duplicación | 0,0 % | |
| V(G) de reservar() | 13 | |
| V(G) de cancelar() | 5 | |
| V(G) acumulada de ServicioCitas | 24 | |
| Hotspot de servicio_citas.py | 240 | |
| Hotspot de main.py | 15 | |
| Concentración de cambios del autor principal | 80 % | |
| Conventional Commits originales | 26,67 % | |
| Hallazgos de Ruff | 1 | |
| Cobertura | No disponible | |
| Número de pruebas unitarias | 13 | E10b |
| Tiempo de ejecución de pruebas | Pendiente de medir | |

### Evidencias de referencia

- [E1 — Versiones del entorno](../evidencias/lab2/E1_20261202T200343Z.txt)
- [E2 — Protección de main](../evidencias/lab2/E2_20261202T200357Z.txt)
- [E2b — Ruleset activo](../evidencias/lab2/E2b_20261202T201443Z.txt)
- [E3 — Funcionamiento de ReservaSalud](../evidencias/lab2/E3_20261209T165354Z.txt)
- [E4 — Línea base de SonarQube Cloud](../evidencias/lab2/E4_20261210T173311Z.txt)
- [E5 — Hotspots, bus factor y complejidad](../evidencias/lab2/E5_20261210T183736Z.txt)

## 13. Riesgos · Lab 2

| ID | Riesgo identificado | Probabilidad | Impacto | Mitigación |
|---|---|---|---|---|
| R-01 | Inyección SQL | | | |
| R-02 | Regresiones durante la refactorización | | | |
| R-03 | Concentración del conocimiento en un desarrollador | | | |
| R-04 | Acoplamiento a PostgreSQL, SMTP y reloj | | | |
| R-05 | Dependencias con vulnerabilidades conocidas | | | |

## 14. Mejora continua y revisión · Lab 2

**Control de versiones:** Git y GitHub.

**Historial de modificaciones:** Pull Requests.

**Frecuencia de revisión:** [Definir frecuencia].

**Responsable de aprobación:** [Definir responsable].

### Evolución prevista

| Versión | Laboratorio | Estado |
|---|---|---|
| v0.1 | Lab 2 | En elaboración |
| Posteriores | Labs 3, 4 y 5 | Planificado |
