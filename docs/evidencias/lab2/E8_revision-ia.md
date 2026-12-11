# Herramienta: ChatGPT | Fecha: 11/12/2026 | Medio: Chat

## Revisión de servicio_citas.py

### 1. SRP
- Línea: 29
- Gravedad: Alta
- Problema: La clase concentra la lógica de negocio, persistencia y notificaciones
- Propuesta: Separar estas responsabilidades en diferentes componentes

### 2. DIP
- Línea: 30
- Gravedad: Alta
- Problema: El servicio crea directamente sus dependencias externas
- Propuesta: Inyectar las dependencias mediante interfaces

### 3. Long Method
- Línea: 67
- Gravedad: Media
- Problema: El método reservar realiza demasiadas operaciones
- Propuesta: Extraer las validaciones, persistencia y notificaciones

### 4. DRY
- Líneas: 67-175
- Gravedad: Media
- Problema: Se repite la lógica de envío de notificaciones SMTP
- Propuesta: Crear un componente común de notificaciones

### 5. Dependencia temporal
- Líneas: 67-175
- Gravedad: Alta
- Problema: El uso directo de datetime.now() dificulta las pruebas deterministas
- Propuesta: Inyectar una abstracción del reloj

### 6. Inyección SQL
- Línea: 179
- Gravedad: Alta
- Problema: La consulta del historial utiliza interpolación de cadenas
- Propuesta: Utilizar una consulta parametrizada

### 7. OCP
- Línea: 67, cálculo de la duración
- Gravedad: Media
- Problema: Las duraciones están definidas en el diccionario DURACIONES y también en una condición dentro de reservar
- Propuesta: Utilizar DURACIONES como única fuente de información

### 8. Acoplamiento con HTTP
- Línea: 67
- Gravedad: Media
- Problema: La lógica de negocio utiliza directamente HTTPException.
- Propuesta: Crear excepciones de dominio y traducirlas a respuestas HTTP en la capa de entrada

### 9. Estilo y legibilidad
- Líneas: 67-175
- Gravedad: Baja
- Problema: Los nombres abreviados como esp, tel y profs pueden dificultar la lectura.
- Propuesta: Utilizar nombres de variables más descriptivos