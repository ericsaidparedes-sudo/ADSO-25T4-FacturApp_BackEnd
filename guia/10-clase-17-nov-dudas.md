# Clase 10 — 17 de noviembre de 2026: Sesión de dudas

> Duración: 1 h 05 min. **No hay código nuevo.** Los compañeros preguntan sus dudas.

## Lo más útil de esta clase

### 1. Errores que tuvieron los compañeros (y su solución)

| Problema | Causa | Solución |
|---|---|---|
| Postman responde **404 Not Found** | Faltaba **`/api/v1`** en la URL | Usar `http://127.0.0.1:5000/api/v1/products` |
| El código no tomaba los cambios | Usó `flask run` sin `--debug` | Usar **`flask run --debug`**: se recarga solo al guardar |
| **500** al crear un producto | La **categoría 1 no existía** (error de llave foránea) | Crear primero la categoría. ✅ Mi backend ya valida eso: responde 400 "category_id does not exist" |
| Después de un error, **todo** seguía fallando | La sesión única de la base de datos "se queda pegada" | Reiniciar el servidor. ✅ Mi backend cierra la sesión al final de cada petición, así que no pasa |

> 💬 "Vayan probando de a poquito. Primero el GET, que es el más sencillo, y después el POST."

### 2. Cómo será la sustentación (repetido)
- En una **sala aparte**, de **10 a 15 minutos**.
- Llegar con **todo listo**: código corriendo, Postman abierto y **probado antes**.
- **Presentación:** nombre completo, ficha, cédula, idea de negocio, tecnologías (lenguaje, base de datos y framework).
- **Prueba en vivo:** te pide crear un cliente, una factura y un detalle de factura (tu parte).
- **2 o 3 preguntas** sobre el código.
- 💬 "El único que debe tener nervios es el que llega con código copiado y pegado sin entenderlo."

### 3. Evidencias
| Evidencias | Qué se entrega | Cuándo |
|---|---|---|
| 2 primeras de la guía 7 | Documento de **estándares de codificación** en Python | Ya |
| 3 siguientes | **Link de GitHub** del backend (y pantallazo de las ramas) | Ya |
| **11 de "codificar el software"** | El **link de GitHub** del backend **sustentado** | **Solo después de sustentar** (si no, nota D) |

### 4. Si haces un proyecto propio (otro negocio)
El profe se lo explicó a una compañera: necesitas **3 entidades + 1 que las integre**. Por ejemplo: niños, docentes, actividades y la **asignación** que los une.
- En mi caso: **contratistas**, **repuestos** (con categorías) y la **remisión con su detalle**, que une contratista + repuestos + usuario de oficina.

### 5. Fechas
- Sustentaciones: **martes 24 y miércoles 25 de noviembre** (preferiblemente).
- Del 1 al 2 de diciembre es "muy difícil". Del 6 al 9 de diciembre, solo si la plataforma sigue abierta.
- "No lo dejen para el otro año: puede llegar otro instructor que pida algo distinto."
- Los compañeros se **inscribieron por turnos** en un archivo de Drive (`utiles/Sustentaciones/TurnosSustentacion`).
