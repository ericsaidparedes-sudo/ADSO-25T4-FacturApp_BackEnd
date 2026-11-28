# Clase 1 — 13 de octubre de 2026: Planear la construcción del software (arquitectura del backend)

> Duración: 1 h 43 min. Instructor: Jorge Ballesteros.
> Evidencias: GA7-220501096-AA1-EV01 y EV02 (se entregan juntas como un **resumen de estándares de codificación en Python para backend + clean code**).

## ¿De qué trata la clase? (en una frase)

El profesor explica **cómo va a estar organizado el backend**: un proyecto separado del front, que recibe **llamadas HTTP** (API REST), las pasa por unas **rutas**, que a su vez usan unos **modelos**, que son los únicos que hablan con la **base de datos**.

---

## 1. Front y back separados (decisión de arquitectura)

- Hasta ahora hicimos un **front** muy sencillo (Flask + HTML: formularios y listas).
- Ahora vamos a hacer un **backend totalmente desacoplado** (separado) del front.
- **No** vamos a hacer **MVC**. En MVC todo va junto en un solo proyecto (el profe lo llama "un sancocho" o "un monolito"): la vista, la lógica y la conexión a la base de datos.
- Van a ser **dos repositorios distintos en GitHub**: uno para el front y otro para el back.
- El backend es **headless** ("sin cabeza"): no muestra pantallas, solo entrega datos en formato de texto (**JSON**).
- El simple hecho de separar front y back **ya es una decisión de arquitectura**.

> 💬 Cómo decirlo en la sustentación:
> "Separé el front del back. El back es headless: no tiene interfaz gráfica, solo recibe peticiones HTTP y responde con datos en JSON. Así puedo conectar después otro front, por ejemplo una app móvil, sin cambiar el back."

### ¿Monolito o microservicios?
- **Microservicios**: cada parte (clientes, productos, facturación) es un sistema aparte, con su propio repositorio, su propio equipo y su propio servidor. Sirve para empresas muy grandes.
- **Nosotros hacemos un monolito**: un solo backend con todo adentro. Aunque tengamos varios fronts (uno para el admin y otro para el cliente), todos se conectan a **este único backend**.
- Regla del profe: **la arquitectura depende del tamaño del problema**. Un sistema de microservicios en Azure, a 5.000 dólares al mes, para la tienda de la esquina no tiene sentido.

---

## 2. ¿Qué es una API REST?

Es la forma de comunicarse con el backend usando **llamadas HTTP**. El front hace una llamada a una dirección (URL) y el back responde.

Ejemplo del profe: `facturaapp.com/api/v1/clientes`
- `api` → es la API
- `v1` → versión 1 de la API
- `clientes` → la **entidad** sobre la que trabajo (las entidades normalmente se nombran **en plural**)

### Métodos HTTP (los verbos)

| Método | Significa | Ejemplo | ¿Lleva ID? |
|---|---|---|---|
| **GET** | Obtener / traer | Traer todos los clientes | No |
| **GET** | Obtener uno | Traer el cliente con ID 1 | Sí |
| **POST** | Enviar / publicar → **crear** | Guardar un cliente nuevo | **No** (todavía no existe, la base de datos le asigna el ID) |
| **PUT** | Actualizar **todo** el registro | Cambiar todos los datos del cliente 1 | Sí |
| **PATCH** | Actualizar **solo algunos** datos | Cambiar solo la contraseña | Sí |
| **DELETE** | Eliminar | Borrar el cliente 1 | Sí |

> 💬 El profe: "POST no lleva ID porque todavía no lo conozco: lo voy a crear."

---

## 3. El flujo completo de una petición (lo MÁS importante de la clase)

El profe dijo: **"Esto es parte de lo que les voy a preguntar cuando sustenten: ¿dónde recibo el GET o el POST, y eso con qué se conecta para llegar a la base de datos?"**

```
 FRONT (pantalla)            BACKEND (no se ve)                          BASE DE DATOS
 ─────────────────          ─────────────────────────────────           ─────────────
 Formulario / lista  ──HTTP──►  RUTA (routes)  ──llama──►  MODELO (models)  ──SQL──►  Tabla
 "Ver cliente 1"     GET /api/v1/clientes/1      get_cliente(1)      clientes
                     ◄──JSON──                ◄──datos──                ◄──registro──
```

1. **Front**: el usuario hace algo, por ejemplo hace clic en "ver cliente".
2. Se hace una **llamada HTTP** (GET, POST...) al backend.
3. La **ruta** (`clients_routes`, el "enrutador") recibe la llamada y sabe qué hacer con ella.
4. La ruta le pide los datos al **modelo** (`Cliente`, una **clase** con los campos: nombre, fecha de nacimiento...).
5. El modelo es **el único que se conecta a la base de datos**. Trae o guarda la información en la **tabla**.
6. La información vuelve: base de datos → modelo → ruta → front (en JSON).

En nuestro proyecto la estructura es **sencilla**: **rutas + modelos**. La lógica de negocio (validaciones) va **dentro de las rutas**. El profe dijo que no vamos a separar más capas (dominio, persistencia, esquemas), porque el sistema es pequeño.

### El ORM
Vamos a usar un **ORM** (SQLAlchemy). Nosotros escribimos el **modelo** (la clase con sus campos) y el ORM **crea solo las tablas** en la base de datos. Luego nos deja insertar y consultar registros **sin escribir SQL**.

### ¿Por qué separar modelos y rutas?
- Si cambio de base de datos (el profe pasó de PostgreSQL a MySQL), **solo cambio el modelo o la conexión**. Las rutas no se tocan. Al profe le tomó **una línea de código**.
- ⚠️ **Error común** que el profe advirtió: conectarse a la base de datos **directamente desde las rutas**. Si después cambias algo, se rompe en muchos lados. **Solo los modelos hablan con la base de datos.**

---

## 4. Estándares de codificación y clean code

- **Estándar de codificación** = acuerdo del equipo sobre cómo nombrar las cosas (variables, clases, archivos) y cómo organizar el código. Lo importante es **ser consistente**.
- **DRY (Don't Repeat Yourself, "no te repitas")**: si un código se repite, conviértelo en una **función** y llámala donde la necesites.
- **Nombres claros**: nada de `numero1` o `edad`. ¿Edad de qué? Mejor `edad_cliente`.
- **El código va en inglés** (`get_clients`, `post_client`, `invoices`). Lo que ve el usuario en pantalla va en español. ¿Por qué? Porque el sistema puede crecer y llegar gente que no habla español.
- **Siempre controlar los errores** (`try / except`). El usuario **nunca** debe ver un error técnico como "unique constraint violated".
- **Mensajes de error y seguridad**: en el login **no** digas "usuario incorrecto" o "contraseña incorrecta" por separado. Di **"datos incorrectos"**, para no darle pistas a un atacante (ataque de **fuerza bruta**).

---

## 5. Validaciones en TRES capas (lo va a pedir en la sustentación)

Ejemplo: el **correo** de un cliente debe ser **único**.

| Capa | Qué hace | Ejemplo |
|---|---|---|
| **Front** | Valida antes de enviar | "El nombre no puede tener números" |
| **Back** (rutas/modelo) | Valida la regla de negocio | Antes de guardar, revisa si el correo ya existe y responde un error claro |
| **Base de datos** | Restricciones | `UNIQUE` en el correo, `NOT NULL` en los obligatorios |

- **Siempre valida en el front, pero no confíes en el front.** Mañana puede llegar una app móvil, u otro sistema, que no valide nada.
- **No confíes solo en la base de datos**, porque su error es técnico y feo.
- Las **reglas de negocio** dicen qué validar. Ejemplo: en un país el teléfono es obligatorio y en otro no.
- 📌 **El profe dijo que él solo hace algunos ejemplos de validaciones y que ustedes deben poner las suyas. El backend que se sustente TIENE que tener validaciones.**

> Frase del profe: "Debo validar en el front, debo validar en el back y debo tener restricciones en la base de datos."

---

## 6. Tareas que dejó

1. **Evidencia**: un documento con los **estándares básicos para programar en Python (backend)** y un resumen de **clean code**, basado en estos dos enlaces:
   - https://apuntes.de/python/estandares-de-estilo-y-buenas-practicas-en-python-uniformidad-y-calidad-de-codigo/
   - https://vergaracarmona.es/clean-code-basico-en-python/
2. **Crear una cuenta de GitHub e instalar Git** (obligatorio). **El backend solo se recibe por GitHub.**
3. **Leer**: qué es un controlador, las rutas, el front, el back, un modelo y una API REST.

---

## 7. ¿Cómo se aplica a MI proyecto (repuestos Postobón)?

| Ejemplo del profe | Mi proyecto |
|---|---|
| clientes | **contratistas** (las empresas que reciben los repuestos) |
| productos | **repuestos** (compresores, válvulas, motores de ventilador...) |
| categorías | **categorías de repuestos** |
| usuarios | **usuarios** (admin y oficina) |
| facturas | **solicitudes / entregas** (lo que se le entrega a cada contratista) |

Ejemplo de flujo en mi proyecto:
`GET /api/v1/repuestos/5` → **ruta** de repuestos → **modelo** `SparePart` → tabla `spare_parts` → responde el repuesto 5 en JSON.
