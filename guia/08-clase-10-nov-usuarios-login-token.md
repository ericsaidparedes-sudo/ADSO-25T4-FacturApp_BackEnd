# Clase 8 — 10 de noviembre de 2026: Usuarios, contraseña encriptada, registro, login y token (JWT)

> Duración: 1 h 55 min. Rama del profe: `HU1001-JWT-Authorization`.
> **Aquí el profe explica EXACTAMENTE cómo será la sustentación.**

## ¿De qué trata la clase? (en una frase)

El profe crea el modelo **`Users`** (con la **contraseña encriptada**), las rutas **`/auth/register`** y **`/auth/login`**, un **token JWT** que se entrega al hacer login y un **decorador `@token_required`** para proteger las rutas. Ese decorador quedó **sin terminar**: se completa en la clase siguiente.

---

## 1. 📌 Cómo es la sustentación (paso a paso, según el profe)

| Paso | Qué haces tú |
|---|---|
| 0. Antes | El profe **graba** la sesión (solo para su archivo). Es en una sala aparte. Solo es pública si tú quieres |
| 1. Presentarte | **Nombre completo, número de documento y número de ficha** |
| 2. Presentar el proyecto | **La idea de negocio** (en tu caso: entrega de repuestos de refrigeración de Postobón a contratistas) |
| 3. Tecnologías | **Python** (lenguaje), **MySQL** (base de datos), **Flask** (framework web), **SQLAlchemy** (ORM), **VS Code** (editor) y **Postman** (pruebas) |
| 4. Arquitectura | Front y back **separados**. El back es una **API REST** con **rutas** (reciben y tienen la lógica de negocio) y **modelos** (conexión a la base de datos) |
| 5. Ejecutar | El código **ya abierto y corriendo**, MySQL encendido y **todos los endpoints probados antes con Postman**. "Si lo terminó hace 5 minutos y no lo ha probado, déjelo para otra clase" |
| 6. Preguntas | **2 o 3 preguntas sencillas**: **dónde** está cada cosa y **cómo fluye** la información |

> 💬 "Si alguien le ayudó (un familiar o la IA), **usted** es quien debe saber explicarlo. Pídanle a la IA que se los explique con palabras sencillas."

### Lo que el profe pide para TU parte (clientes, factura y detalle)
- Crear **cliente**, editar cliente y traer **todos** los clientes.
- Crear **factura** y crear **detalle de factura**.
- Traer **todas** las facturas, una factura **por id** y una factura **por número de factura**.
- ⭐ **Factura completa**: el **encabezado + todos los detalles en una sola respuesta**. Consulta **dos tablas**.
- Además deben funcionar productos, categorías, registro y login.

### Fechas (dichas en esta clase)
| Fecha | Qué |
|---|---|
| 17 y 18 de nov | Dudas. Quien esté listo puede sustentar |
| **24 y 25 de nov** | Sustentaciones |
| **1 y 2 de dic** | Últimas sustentaciones (**fecha máxima**). El profe no asegura poder recibir esos días por el cierre de año |
| Consejo | "No lo dejen para el final. El año que viene puede cambiar el instructor y pedir algo distinto" |

---

## 2. Modelo `Users` (`models/users.py`)

```python
import enum
from werkzeug.security import check_password_hash, generate_password_hash

class Role(str, enum.Enum):          # ENUMERABLE: solo existen estos roles
    ADMIN = 'ADMIN'
    SELLER = 'SELLER'                # vendedor

class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    email = Column(String(255), unique=True, nullable=False)   # el email es el "usuario" para entrar
    password_hash = Column(String(255), nullable=False)        # ¡NO la contraseña, sino su HASH!
    name = Column(String(255), nullable=False)                 # no es único (puede haber homónimos)
    role = Column(...)                                          # ADMIN o SELLER
    is_active = Column(Boolean, ...)

    def __init__(self, email, password, name, role):
        self.password_hash = generate_password_hash(password)  # se encripta al crear

    def check_password(self, password):                        # para el login
        return check_password_hash(self.password_hash, password)

    def get_by_email(email): ...
    def save(self): ...
```

### ¿Por qué encriptar la contraseña? (ejemplo del profe)
Si la contraseña se guarda **tal cual**, el administrador de la base de datos podría verla, entrar como un **superadministrador**, bajar el precio de 5 televisores de $20 millones a $100.000, decirle a un amigo que los compre y volver a subir el precio. **¡Y el fraude quedaría a nombre del otro usuario!**

- **Hash de una sola vía**: no se puede "desencriptar". Para el login se **vuelve a encriptar** lo que escribe el usuario y se **compara** con el hash guardado.
- Si alguien copia el hash y lo usa como contraseña, **no funciona**.

---

## 3. Rutas de autenticación (`routes/.../auth_routes.py`)

Es de las pocas rutas que **no** se llaman igual que una entidad.

### `POST /auth/register`
- Recibe `email`, `password`, `name`, `role`.
- Valida: campos obligatorios, **contraseña de al menos 6 caracteres** y **email que no exista ya**.
- 💡 Tarea opcional: exigir una contraseña más fuerte con una **expresión regular** (mayúscula, minúscula, número y carácter especial).
- **No** devuelve la contraseña en la respuesta.

### `POST /auth/login`  ⚠️ es **POST**, no GET (en clase le salió **405 Method Not Allowed** por usar GET)
- Recibe `email` y `password`.
- Si el email no existe **o** la contraseña está mal → **un solo mensaje genérico**: "Invalid credentials". Así no se le dan pistas a un atacante (fuerza bruta).
- Si todo está bien → devuelve el **token**:
```json
{ "success": true, "access_token": "eyJhbGciOi...", "token_type": "Bearer", "expires_in": 7200, "user": {...} }
```

---

## 4. El token JWT (`utils/auth.py`)

- Se crea la carpeta **`utils/`** (con su `__init__.py`) para **utilidades** que se usan en varias partes.
- Librería: **`PyJWT`** → `pip install PyJWT`. ⚠️ **No** `pip install jwt`: es otra librería con el mismo nombre de módulo, y al profe le falló por eso ("has no attribute encode").
- En `app.py` se configura una llave secreta: `app.config['JWT_SECRET_KEY'] = '...'`.

```python
def generate_token(user, expires_in_hours=2):
    payload = {
        'user_id': user.id, 'email': user.email, 'role': user.role,
        'iat': datetime.now(timezone.utc),                              # cuándo se creó
        'exp': datetime.now(timezone.utc) + timedelta(hours=expires_in_hours),  # cuándo vence
    }
    return jwt.encode(payload, current_app.config['JWT_SECRET_KEY'], algorithm='HS256')
```

### 🎫 ¿Qué es el token? (analogía del profe)
Es como la **tarjeta de visitante de un edificio**. La seguridad real fue **en la portería**, donde mostraste la cédula: eso es el login con usuario y contraseña. La tarjeta te deja entrar a las oficinas permitidas **por un tiempo** (2 horas).
- Si alguien **copia** la tarjeta (el token), podría entrar. Por eso el token **vence**. En sistemas más seguros, además se amarra a la IP.

### El decorador `@token_required`
```python
from functools import wraps

def token_required(f):
    @wraps(f)                       # convierte esto en un DECORADOR propio
    def decorated(*args, **kwargs):
        # 1. Lee el encabezado:  Authorization: Bearer <token>
        # 2. Si no hay token → 401 "Token is missing"
        # 3. Decodifica con la llave secreta. Si venció → "Token has expired". Si es falso → "Invalid token"
        # 4. Busca al usuario en la BD. Si no existe → "User not found"
        return f(*args, **kwargs)
    return decorated
```
Y se usa **encima** de la ruta que quieres proteger:
```python
@products_bp.route('/products', methods=['POST'])
@token_required
def post_product(): ...
```
- **Sin token** → el sistema responde "usted no tiene token".
- En **Postman**: pestaña **Authorization → Bearer Token** → pegas el `access_token` del login.
- ⚠️ En clase **le falló** al pasar el "usuario actual" a la función. **Se termina en la clase del 11 de noviembre.**

---

## 5. Reflexión del profe sobre el "producto mínimo viable"
El MVP lo decide el **Product Owner**. Podría haber sido solo los CRUD, o CRUD + seguridad, o CRUD + seguridad + front conectado... El profe, haciendo de Product Owner, decidió: **CRUD + validaciones + paginación + login con token y roles**.

## 6. Preguntas probables en la sustentación
- ¿Cómo guardas las contraseñas? → Como **hash**, con `generate_password_hash`. No se pueden desencriptar.
- ¿Por qué el login responde "Invalid credentials" sin decir qué estuvo mal?
- ¿Qué es un token JWT? ¿Qué lleva adentro? ¿Cuándo vence?
- ¿Cómo proteges una ruta? → Con el decorador **`@token_required`**. Muéstrame dónde está.
- ¿Dónde se envía el token? → En el encabezado `Authorization: Bearer ...`
