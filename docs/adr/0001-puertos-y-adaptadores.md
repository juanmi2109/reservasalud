# ADR-0001: Adoptar una arquitectura de puertos y adaptadores

- **Estado:** propuesta
- **Fecha:** 2026-12-11
- **Decisores:** desarrollador, revisor y Tech Lead.

## Contexto

### Diagnóstico de la arquitectura actual

| Indicador | Valor |
|---|---:|
| Complejidad ciclomática de reservar() | 13 |
| Complejidad ciclomática de cancelar() | 5 |
| Complejidad acumulada de ServicioCitas | 24 |
| Cambios en servicio_citas.py | 10 |
| Puntuación hotspot de servicio_citas.py | 240 |
| Puntuación hotspot de main.py | 15 |
| Concentración de cambios del autor principal | 80 % |
| Dependencias externas de ServicioCitas | 3 |
| Deuda técnica | 36 minutos |
| Ratio de deuda técnica | 0,3 % |

### Evidencias

- [Arquitectura inicial](../arquitectura-inicial.png)
- [E4 — Línea base de SonarQube Cloud](../evidencias/lab2/E4_20261210T173311Z.txt)
- [E5 — Hotspots, bus factor y complejidad](../evidencias/lab2/E5_20261210T183736Z.txt)

**Problema arquitectónico:** [Explicar el acoplamiento de ServicioCitas y cómo afecta a la mantenibilidad y la capacidad para realizar pruebas.]

## Opciones consideradas

### 1. Arquitectura de puertos y adaptadores

- Ventajas:
- Inconvenientes:

### 2. Arquitectura tradicional por capas

- Ventajas:
- Inconvenientes:

### 3. Mantener la arquitectura actual

- Ventajas:
- Inconvenientes:

## Decisión

**Alternativa seleccionada:** arquitectura de puertos y adaptadores.

**Justificación:** [Explicar por qué esta alternativa responde mejor a los problemas identificados en el diagnóstico.]

## Consecuencias

### Positivas

[Valorar la separación de responsabilidades, la testabilidad y la sustitución de dependencias externas.]

### Negativas

[Valorar el esfuerzo de refactorización, el aumento de abstracciones y el riesgo de regresiones.]

### Cómo sabremos si nos equivocamos

| Indicador | Umbral de aceptación |
|---|---|
| Pruebas de caracterización superadas | |
| Pruebas unitarias ejecutables sin Docker | |
| Contratos de arquitectura incumplidos | |
| Complejidad ciclomática | |
