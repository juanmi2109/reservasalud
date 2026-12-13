# ADR-0003: Eliminar la dependencia python-multipart

- Estado: Aceptada
- Fecha: 2026-12-13
- Relación: Plan de ACS, RC1, seguridad y gate G1

## Contexto

Durante la primera ejecución del pipeline de calidad del PR #20,
Trivy detectó cuatro vulnerabilidades de severidad alta en la
dependencia python-multipart 0.0.17:

- CVE-2024-53981.
- CVE-2026-24486.
- CVE-2026-42561.
- CVE-2026-53539.

La dependencia fue introducida en el commit af6ec61 para una futura
funcionalidad de subida de justificantes médicos que quedó aplazada.

La inspección del código fuente no encontró usos de multipart,
Form ni UploadFile. La consulta de las dependencias instaladas
tampoco mostró paquetes que requiriesen python-multipart.

El gate G1 bloqueó correctamente el pipeline debido a estas
vulnerabilidades.

## Alternativas consideradas

### 1. Actualizar la dependencia

Actualizar python-multipart a una versión que corrija las cuatro
vulnerabilidades.

Ventaja: permite conservar la dependencia para una futura
funcionalidad.

Inconveniente: mantiene una dependencia innecesaria y aumenta
la superficie de ataque y el coste de mantenimiento.

### 2. Eliminar la dependencia

Eliminar python-multipart de requirements.in, regenerar el
lockfile y desinstalarla del entorno virtual.

Ventaja: elimina las vulnerabilidades asociadas a esta dependencia
y reduce la superficie de ataque.

Inconveniente: será necesario reconsiderar su incorporación si
se implementa la subida de justificantes médicos.

### 3. Aceptar el riesgo

Mantener la versión vulnerable y documentar una excepción.

Ventaja: no requiere modificar las dependencias actuales.

Inconveniente: conserva cuatro vulnerabilidades altas sin una
necesidad funcional que justifique el riesgo.

## Decisión

Se adopta la alternativa 2: eliminar python-multipart.

No existe una necesidad funcional actual que justifique mantener
esta dependencia.

Se elimina de requirements.in y se regenera requirements.txt
mediante pip-compile, sin modificar manualmente el lockfile.

No se desactivan reglas de Trivy ni se introducen excepciones
para las vulnerabilidades detectadas.

## Consecuencias

- Reducción de la superficie de ataque.
- Eliminación de una dependencia directa innecesaria.
- Reducción del mantenimiento de dependencias.
- Conservación del comportamiento actual de la aplicación.
- Necesidad de reevaluar la dependencia si se implementa la
  funcionalidad de subida de justificantes médicos.

## Verificación

Tras eliminar la dependencia:

- Las 45 pruebas automatizadas pasan en 6,19 segundos.
- El lockfile deja de contener python-multipart.
- No se modifican las versiones de las demás dependencias.
- La validación definitiva de Trivy queda pendiente de la
  siguiente ejecución del pipeline.

## Evidencias

- E13a: bloqueo inicial del gate G1.
- E13b: pendiente de la ejecución posterior a la corrección.
- PR: https://github.com/juanmi2109/reservasalud/pull/20
- Pipeline inicial:
  https://github.com/juanmi2109/reservasalud/actions/runs/49103054535
