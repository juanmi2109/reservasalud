# Revisión estructural

## F.1 - Revisión propia

| Archivo y línea | Principio o code smell | Etiqueta | Bloqueante | Motivo | Propuesta de mejora |
|---|---|---|---|---|---|
| servicio_citas.py:29 | SRP | issue | No | La clase tiene demasiadas responsabilidades, ya que gestiona las citas, la base de datos y las notificaciones. | Separar las responsabilidades en diferentes componentes. |
| servicio_citas.py:30 | DIP | issue | No | El servicio depende directamente de tecnologías externas, lo que dificulta las pruebas unitarias. | Utilizar interfaces e inyección de dependencias. |
| servicio_citas.py:67 | Long Method | suggestion | No | El método reservar es demasiado largo y mezcla validaciones, consultas SQL y notificaciones. | Dividir el método en operaciones más pequeñas y fáciles de mantener. |

### Valoración de la revisión propia

El principal problema que he encontrado es que ServicioCitas concentra demasiadas responsabilidades en una sola clase. Esto hace que sea más difícil modificar una parte del código sin afectar a las demás.

También dificulta las pruebas unitarias, ya que la lógica de negocio depende directamente de la base de datos, del sistema de notificaciones y del reloj del sistema.

Considero que la prioridad debe ser separar estas responsabilidades e invertir las dependencias.

## F.3 - Auditoría de la revisión de IA

| Comentario de la IA | Clasificación | Prueba que lo demuestra |
|---|---|---|
| Incumplimiento de SRP | Correcto | ServicioCitas gestiona reservas, persistencia y notificaciones. |
| Incumplimiento de DIP | Correcto | El constructor crea directamente el motor de SQLAlchemy. |
| Long Method | Correcto | El método reservar ocupa desde la línea 67 hasta la 142. |
| Código duplicado | Correcto | Reservar y cancelar repiten la creación y el envío de mensajes SMTP. |
| Dependencia temporal | Correcto | Reservar y cancelar utilizan datetime.now() directamente. |
| Inyección SQL | Correcto | Las evidencias E7a y E7b muestran el fallo y su posterior corrección. |
| Incumplimiento de OCP | Correcto | Las duraciones están definidas en DURACIONES y en una condición dentro de reservar. |
| Acoplamiento con HTTP | Correcto | La lógica de negocio utiliza HTTPException directamente. |
| Nombres de variables poco descriptivos | Discutible | Las variables esp, tel y profs son abreviaturas comprensibles dentro de su contexto. |

### Resultado de la auditoría

| Clasificación | Número de comentarios |
|---|---:|
| Correctos | 8 |
| Discutibles | 1 |
| Incorrectos | 0 |
| Total | 9 |

El porcentaje de comentarios correctos es:

8 / 9 × 100 = 88,89 %.

El porcentaje de comentarios discutibles es:

1 / 9 × 100 = 11,11 %.

### Comparación entre la revisión propia y la revisión de IA

En mi revisión propia identifiqué tres problemas principales: el incumplimiento de SRP, el incumplimiento de DIP y el método reservar demasiado largo.

La revisión de IA coincidió con estos tres problemas y añadió otros aspectos, como la duplicación del código de notificaciones, la dependencia del reloj del sistema y el acoplamiento de la lógica de negocio con HTTP.

La IA también señaló la vulnerabilidad de inyección SQL, que ya se había identificado durante el diagnóstico y corregido en la Parte E.

No considero que todos los comentarios tengan la misma importancia. Por ejemplo, utilizar nombres de variables abreviados puede ser mejorable, pero no supone un problema tan importante como depender directamente de la infraestructura.

### ¿Puede la IA sustituir a un revisor humano?

Considero que no. La IA resulta útil para detectar problemas que pueden pasar desapercibidos y para obtener una segunda opinión sobre el código.

Sin embargo, es necesario comprobar sus comentarios, ya que puede interpretar mal el contexto del proyecto o dar demasiada importancia a cuestiones de estilo.

El revisor humano debe decidir qué problemas son relevantes, cuáles deben corregirse y cuáles pueden aceptarse.

## F.4 - Revisión entre compañeros

La revisión entre compañeros permite comprobar los cambios desde otro punto de vista y detectar problemas que el autor puede haber pasado por alto.

También ayuda a repartir el conocimiento del proyecto entre varias personas, reduciendo el riesgo asociado al bus factor identificado en la Parte C.

Los cambios deben revisarse mediante Pull Requests antes de incorporarse a la rama main.

## Mejoras aplicadas durante la Parte G

| Problema identificado | Mejora aplicada |
|---|---|
| Incumplimiento de SRP | Separación del dominio, los casos de uso, los adaptadores y la API. |
| Incumplimiento de DIP | Definición de puertos e inyección de dependencias. |
| Long Method | Extracción de las validaciones y separación de los casos de uso. |
| Duplicación de código SMTP | Creación de un adaptador de notificaciones. |
| Dependencia temporal | Introducción del puerto Reloj y del doble RelojFijo. |
| Inyección SQL | Uso de consultas parametrizadas. Corrección realizada en la Parte E y conservada durante la refactorización. |
| Acoplamiento con HTTP | Uso de excepciones de dominio que se traducen a respuestas HTTP desde la API. |

Después de la refactorización, la complejidad ciclomática máxima ha pasado de 13 a 8.

Las 32 pruebas de caracterización siguen pasando y se han añadido 13 pruebas unitarias que pueden ejecutarse sin Docker.

Además, se han definido tres contratos de arquitectura mediante import-linter para evitar que vuelvan a aparecer dependencias incorrectas entre las capas.

## Conclusión

La revisión estructural ha servido para identificar los principales problemas del código original y justificar la refactorización a una arquitectura de puertos y adaptadores.

La nueva arquitectura permite separar mejor las responsabilidades, facilita las pruebas unitarias y reduce el acoplamiento con las tecnologías externas.

La revisión humana y la revisión asistida por IA son complementarias, pero las observaciones deben comprobarse antes de aplicar cualquier cambio.

## Referencias

- [E8 - Revisión asistida por IA](evidencias/lab2/E8_revision-ia.md)
- [PR #15 - Revisión estructural](https://github.com/juanmi2109/reservasalud/pull/15)
- [ADR-0001 - Puertos y adaptadores](adr/0001-puertos-y-adaptadores.md)
- [PR #17 - Refactorización](https://github.com/juanmi2109/reservasalud/pull/17)
- [ADR-0002 - Arquitectura como prueba](adr/0002-arquitectura-como-prueba.md)
