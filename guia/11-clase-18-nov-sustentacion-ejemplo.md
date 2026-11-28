# Clase 11 — 18 de noviembre de 2026: Sustentación de ejemplo (en vivo)

> Duración: 1 h 20 min. Un compañero (Kevin) sustenta **en público** para que todos vean cómo es. Luego otro compañero (John) sustenta en privado.

## 1. El paso a paso exacto (dicho por el profe)

| # | Paso | Detalle |
|---|---|---|
| 0 | **Antes** | La semana de sustentaciones la sesión empieza **a las 6:30 p. m.** **Desde las 6:15** debes tener el código corriendo, Postman listo y **todo probado** |
| 1 | Se graba | Solo para el archivo del profe (auditorías). No se publica |
| 2 | Presentarte | **Nombre completo → número de documento → número de ficha** (en ese orden) |
| 3 | Proyecto | Idea de negocio y tecnologías. Aclarar que lo que presentas es **el backend** |
| 4 | Prueba en vivo | "Crea un cliente" o "crea una factura" → **desde Postman** |
| 5 | Base de datos | "Muéstrame que se creó" → phpMyAdmin o Workbench |
| 6 | Preguntas | "**¿Dónde se recibió eso en el código y cuál es el camino hasta la base de datos?**" y "**Muéstrame el modelo**" |
| 7 | Resultado | Si fallas **1 de 3** preguntas, no pasa nada (el profe te explica). Si no sabes nada → "prepárala mejor" y repites |
| 8 | Si apruebas | Cargas **el link de GitHub** en las **11 evidencias** y te pone **A** |

## 2. ⚠️ Lo más importante: tú lo muestras con POSTMAN, no con el navegador

Kevin hizo su proyecto (un **spa de uñas**) en **PHP con Laravel**, como **MVC** (front y back juntos). Por eso él lo mostró en el navegador.

> 💬 El profe, varias veces: "**Ustedes no me tienen que mostrar el front.** Él lo muestra así porque su arquitectura es distinta. **Ustedes me muestran todo por Postman.**"

## 3. Las preguntas que le hicieron a Kevin (y la respuesta correcta)

| Pregunta del profe | Respuesta correcta | En TU proyecto |
|---|---|---|
| "Desde que la persona hizo clic, **¿dónde se recibió** en el código?" | En el **controlador** (Kevin se puso nervioso y dijo "en la base de datos") | En la **ruta**: por ejemplo `src/routes/v1/invoices_routes.py` → función `post_invoices()` |
| "¿Eso que me muestras qué es? ¿Una vista? ¿Un controlador?" | Una **vista**: el HTML que ve el navegador | No tienes vistas. Tienes **rutas** y **modelos** |
| "**Muéstrame el modelo** que se conecta con la base de datos" | Ir a la carpeta del **modelo** | `src/models/invoices.py` (clase `Invoices`) |
| "¿Por qué tu modelo no tiene tipos de datos?" | PHP no usa un ORM. En Python con **SQLAlchemy** el modelo dice los tipos (`String`, `Float`...) y **crea las tablas solo (Code First)** | Tu modelo **sí** tiene tipos y **crea las tablas solo** con `create_all` |
| "Ese botón de editar, ¿qué hace? Muéstrame el código" | Envía un **PUT** para actualizar | `PUT /api/v1/clients/<id>` → `put_clients()` |

> 💬 "**Con que yo le hable de modelo y usted al menos se vaya a la carpeta del modelo, ya sé que no está tan perdido.** No le voy a pedir que me explique la línea 2, 3, 4, 5."
>
> 💬 "Con solo ver cómo navegas el código, sé que lo hiciste tú. **Aprobado.**"

### Lo que el profe destacó para los de Python (¡tú!)
Kevin tuvo que **crear la base de datos a mano** y luego "conectar todo por código". En cambio, con SQLAlchemy:
> "Mire que yo estoy escribiendo este código con SQLAlchemy, que tiene la información para construir el objeto en la base de datos. **La tabla con sus columnas se crea desde el código.** Eso se llama **Code First**. **Ustedes deben ser capaces de decir eso, y no como loros, sino entendiendo el porqué.**"

## 4. Otros detalles
- La sustentación de Kevin **tardó mucho más** porque el profe aprovechó para explicar. Una normal dura **10 a 15 minutos**.
- Kevin ya tenía un proyecto propio (para el emprendimiento de una amiga), y el profe se lo aceptó en vez del de clase: "**Para qué le pido otro código si él ya hizo uno y lo puede explicar.**"
- Ese mismo día **John** sustentó en privado (15 a 20 minutos) y aprobó.
- **El próximo año:** se conecta el front con el back, y se presenta con **un video** (no con sustentación en vivo).
