# 🎯 Guía rápida para la sustentación

> Léela completa el día antes. Son **10 a 15 minutos** y el profe pregunta **DÓNDE están las cosas**, no línea por línea.

## ✅ Lista de chequeo (15 minutos ANTES)

1. **MySQL encendido** (se enciende solo con Windows; si no: *Servicios* → `MySQL80` → *Iniciar*).
2. **VS Code** abierto en `C:\Users\erics\proyectos\ADSO-25T4-FacturApp_BackEnd`.
3. **Backend corriendo.** En la terminal (Git Bash):
   ```bash
   source .venv/Scripts/activate
   cd src
   flask run --debug
   ```
   (Ojo: el profe ejecuta desde `src`. Si te sale `No module named 'src'`, ejecuta desde la carpeta del proyecto: `flask --app src.app run --debug`.)
4. **Postman** abierto con la colección **Test FacturApp** y el ambiente **FacturApp Local** seleccionado.
5. Haz **Login ADMIN** (guarda el token solo) y prueba **Health check** y **Get products**.
6. **phpMyAdmin o MySQL Workbench** abierto en la base `facturapp_25t4`.

**Usuarios de prueba:**
| Rol | Email | Contraseña |
|---|---|---|
| ADMIN | `admin@postobon.com` | `Admin123` |
| SELLER (oficina) | `oficina@postobon.com` | `Oficina123` |

---

## 🗣️ Tu presentación (dila así)

> "Buenas noches. Mi nombre es **[nombre completo]**, documento **[número]**, ficha **[número]**.
>
> Mi proyecto es **FacturApp para Postobón**: controla la **entrega de repuestos de refrigeración** (compresores, válvulas, motores...) a las **empresas contratistas** que reparan las neveras. La oficina registra una **remisión**, le agrega los repuestos, el sistema **descuenta el inventario** y calcula el total.
>
> Usé **Python** como lenguaje, **Flask** como framework web, **MySQL** como base de datos, **SQLAlchemy** como ORM, **PyJWT** para el token, **VS Code** como editor y **Postman** para las pruebas.
>
> La arquitectura separa el **front** del **back**. Lo que presento es el **backend**, una **API REST** con **rutas**, que reciben las peticiones y validan, y **modelos**, que son los únicos que hablan con la base de datos. Tiene **login con token JWT** y **dos roles**: ADMIN y SELLER (la oficina)."

---

## 🔁 El recorrido de una petición (LA pregunta más importante)

Ejemplo: **crear una remisión**, `POST /api/v1/invoices`

```
Postman ──POST /api/v1/invoices──►  src/routes/v1/invoices_routes.py  →  post_invoices()
                                       1. @token_required   (src/utils/auth.py)  ¿tiene token?  → 401
                                       2. @role_required    (src/utils/auth.py)  ¿ADMIN/SELLER? → 403
                                       3. lee el JSON con request.get_json()
                                       4. VALIDA: ¿el contratista existe y está activo? ¿el usuario es SELLER? → 400
                                       5. Invoices(client_id, user_id)  →  .save()
                                                    │
                                                    ▼
                                    src/models/invoices.py → save(): session.add() + session.commit()
                                                    │  (SQLAlchemy lo traduce a INSERT INTO invoices ...)
                                                    ▼
                                                 MySQL: tabla invoices
◄──── 201 + JSON de la remisión ────
```

**Frase para decirlo:** "La petición llega a la **ruta** en `routes/v1`. Los **decoradores** revisan el token y el rol. La ruta **valida** los datos y le pide al **modelo** que guarde. El modelo usa la **sesión de SQLAlchemy**, que traduce a SQL y lo guarda en MySQL. La respuesta vuelve en **JSON**."

---

## 📁 Dónde está cada cosa (para cuando te pidan "muéstrame…")

| Te pregunta | Vas a… |
|---|---|
| "¿Dónde arranca la aplicación?" | `src/app.py` (crea `app = Flask(...)`, registra las rutas y hace `create_all`) |
| "¿Dónde está la conexión a la base de datos?" | `src/models/__init__.py` (`engine`, `session`, `Base`). Lee los datos de `.env` |
| "Muéstrame el modelo de …" | `src/models/` → `clients.py`, `invoices.py`, `invoice_details.py`, `products.py`, `categories.py`, `users.py` |
| "¿Dónde se crean las tablas?" | `src/app.py` → `Base.metadata.create_all(engine)` (**Code First**) |
| "¿Dónde registras las rutas?" | `src/routes/__init__.py` → `register_routes(app)` |
| "¿Dónde recibes el POST de …?" | `src/routes/v1/<entidad>_routes.py` → la función con `methods=['POST']` |
| "¿Dónde validas que el documento no se repita?" | `src/routes/v1/clients_routes.py` → `validate_client` (usa `Clients.get_by_document_number`) |
| "¿Dónde se descuenta el stock?" | `src/routes/v1/invoice_details_routes.py` → `post_invoice_details()`: `product.stock = product.stock - quantity` |
| "¿Dónde se devuelve el stock al cancelar?" | `src/routes/v1/invoices_routes.py` → `cancel_invoice()` (ciclo `for` sobre los detalles) |
| "¿Dónde se genera el token?" | `src/utils/auth.py` → `generate_token()`. Se llama en `auth_routes.py` → `login()` |
| "¿Dónde se revisa el rol?" | `src/utils/auth.py` → `role_required()` |
| "¿Cómo guardas la contraseña?" | `src/models/users.py` → `generate_password_hash()` (hash de una sola vía) |
| "¿Qué librerías usa?" | `requirements.txt` |

---

## ❓ Preguntas probables y respuestas cortas

| Pregunta | Respuesta |
|---|---|
| ¿Qué es un ORM? | Conecta las **clases de Python** con las **tablas** y traduce a SQL. Uso **SQLAlchemy** con el driver **PyMySQL** |
| ¿Qué es Code First? | Escribo los **modelos** y el ORM **crea las tablas** solo |
| ¿Qué es una API REST? | Un backend que recibe **peticiones HTTP** (GET, POST, PUT, DELETE) y responde en **JSON** |
| ¿GET, POST, PUT y DELETE? | Traer, crear, actualizar y eliminar. En las remisiones, el DELETE **cancela** (no borra: `active = 0`) |
| ¿Qué es un Blueprint? | El objeto de Flask que **escucha las rutas** de una entidad. Se registra en `register_routes` |
| ¿Qué es un decorador? | Lo que va con **`@`** encima de una función. Por ejemplo `@token_required` exige el token |
| ¿Qué es el token JWT? | La "**tarjeta de visitante**" que entrega el login. Dura 2 horas y va en `Authorization: Bearer ...` |
| ¿Por qué el login dice "Invalid email or password" sin precisar? | Para **no darle pistas** a un atacante (fuerza bruta) |
| ¿Qué significan 200, 201, 400, 401, 403, 404 y 409? | OK, creado, datos malos, sin token, sin permiso, no existe, conflicto de estado (remisión completada o cancelada) |
| ¿Por qué paginas? | Para no traer miles de registros de golpe (lento y gasta datos). Uso `?page=1&per_page=3` |
| ¿Validaciones en 3 capas? | **Front** (luego) + **back** (rutas) + **base de datos** (`nullable=False`, `unique=True`, llaves foráneas) |
| ¿Por qué validar antes de asignar? (R1) | La sesión es una sola: un cambio a medias se guardaría en la siguiente petición |
| ¿Qué agregaste tú? | Validar que la categoría exista antes de crear un repuesto; **cerrar la sesión después de cada petición** (así no se "pega"); la consulta de la **remisión completa** (`/invoices/<id>/full`) |

---

## 🧪 Demostración sugerida en Postman (si te deja elegir)

1. **Login OFICINA (SELLER)**.
2. **Create invoice** → `{"client_id": 1, "user_id": 2}` → **201**.
3. **Add product to invoice** → `{"product_id": 2, "quantity": 2}` → **201**. Muestra en phpMyAdmin que el **stock bajó**.
4. **Get FULL invoice** → encabezado + contratista + repuestos.
5. **Login ADMIN** → **Cancel invoice** → el stock **vuelve**.
6. Muestra un error controlado: **Add product - not enough stock (400)**.
