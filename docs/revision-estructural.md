# Revisión estructural

## F.1 - Revisión propia

| Archivo y línea | Principio o code smell | Etiqueta | Bloqueante | Motivo | Propuesta de mejora |
|---|---|---|---|---|---|
| servicio_citas.py:29 | SRP | issue | No | La clase tiene demasiadas responsabilidades, ya que gestiona las citas, la base de datos y las notificaciones. | Separar las responsabilidades en diferentes componentes |
| servicio_citas.py:30 | DIP | issue | No | El servicio depende directamente de tecnologías externas, lo que dificulta las pruebas unitarias. | Utilizar interfaces e inyección de dependencias |
| servicio_citas.py:67 | Long Method | suggestion | No | El método reservar es demasiado largo y mezcla validaciones, consultas SQL y notificaciones. | Dividir el método en operaciones más pequeñas y fáciles de mantener |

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
