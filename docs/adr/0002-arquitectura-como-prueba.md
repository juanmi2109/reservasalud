# ADR-0002 — Arquitectura como prueba

## Estado

Aceptada.

## Fecha

2026-12-12.

## Contexto

La ADR-0001 establece una arquitectura de puertos y adaptadores
para ReservaSalud, separando el dominio, la aplicación, los
adaptadores de infraestructura y la API.

Sin embargo, documentar una arquitectura no garantiza que se
respete durante la evolución del software.

Una dependencia incorrecta puede introducir acoplamiento entre
capas, dificultar las pruebas unitarias y reducir la mantenibilidad.

Es necesario disponer de un mecanismo automático que detecte
estas infracciones, tanto directas como transitivas.

## Decisión

Utilizar import-linter 2.17 para convertir las restricciones
de arquitectura en contratos ejecutables.

Los contratos se definen en pyproject.toml:

1. Arquitectura por capas:
   api > adaptadores > aplicacion > dominio.

2. Independencia del dominio respecto a frameworks y tecnologías
   de infraestructura.

3. Independencia de los casos de uso respecto a las tecnologías
   de infraestructura prohibidas.

Se activa include_external_packages para incluir las dependencias
externas y de la biblioteca estándar en el análisis.

Los contratos se comprobarán mediante el comando lint-imports.

En la Parte I se integrará esta comprobación en pre-commit (G0)
y en el pipeline de integración continua (G1).

## Alternativas consideradas

### Revisión manual

Comprobar las dependencias durante la revisión de cada PR.

Se descarta como único mecanismo porque depende de la atención
del revisor y dificulta detectar dependencias transitivas.

### Prueba propia mediante ast

Implementar un analizador de importaciones utilizando el módulo
ast de Python.

Se descarta porque exige desarrollar y mantener un analizador
propio, incluyendo la resolución de dependencias transitivas.

### Import-linter

Permite declarar contratos de arquitectura y comprobarlos
automáticamente mediante el análisis del grafo de dependencias.

Se selecciona por su configuración declarativa, facilidad de
integración y capacidad para detectar dependencias transitivas.

## Consecuencias positivas

- Detección temprana de infracciones arquitectónicas.
- Menor dependencia de las revisiones manuales.
- Protección de la independencia del dominio.
- Mayor mantenibilidad y capacidad para realizar pruebas.
- Comprobación reproducible sin necesidad de Docker.
- Verificación automática del requisito RC-2 del plan de ACS.

## Consecuencias negativas

- Se introduce una herramienta adicional de análisis estático.
- Los contratos deben mantenerse cuando evoluciona la arquitectura.
- Los contratos no garantizan por sí solos el cumplimiento de
  todas las propiedades de calidad del sistema.

## Riesgos aceptados

Existe el riesgo de que se introduzcan excepciones mediante
ignore_imports para evitar que un contrato falle.

Toda excepción deberá estar justificada mediante una ADR y
someterse a revisión antes de incorporarse a main.

No se permite introducir excepciones únicamente para conseguir
que los controles de arquitectura pasen.

## Verificación

La configuración se ha validado mediante una prueba de fuego.

Se introdujeron temporalmente importaciones de smtplib y
sqlalchemy en dominio/modelos.py.

Import-linter detectó las infracciones del dominio y las
dependencias transitivas de los casos de uso.

Después se restauró el archivo original y se volvieron a
comprobar los contratos.

## Evidencias

- [E11a — Contratos rotos](../evidencias/lab2/E11a_20261212T182021Z.txt)
- [E11b — Contratos cumplidos](../evidencias/lab2/E11b_20261212T182358Z.txt)

## Referencias

- [ADR-0001 — Puertos y adaptadores](0001-puertos-y-adaptadores.md)
- [Plan de ACS](../quality/PLAN-ACS.md)
- [Documentación de import-linter](https://import-linter.readthedocs.io/)
