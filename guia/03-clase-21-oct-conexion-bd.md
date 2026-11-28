# Clase 3 — 21 de octubre de 2026: Conexión a la base de datos y primer modelo (Code First)

> Duración: 2 h 05 min. **Primera clase con código del backend.**
> No cubre evidencias todavía ("vamos a estar 2 o 3 semanas sin evidencias; antes de subirlas viene la **sustentación**").

## ¿De qué trata la clase? (en una frase)

El profe crea la aplicación Flask del backend, la **conecta con MySQL usando SQLAlchemy** (un ORM) y hace que **el código cree solo la tabla `categories`** en la base de datos. A esto se le llama **Code First**.

---

## 1. Code First vs. Database First

| | Database First | **Code First** (lo que usamos) |
|---|---|---|
| ¿Qué se hace primero? | La base de datos, con SQL | Los **modelos en Python** |
| ¿Quién crea las tablas? | Tú, a mano | **El ORM**, automáticamente |
| Ventaja | Control total del SQL | Es fácil rastrear los cambios en el código. Si cambias de motor de base de datos (MySQL → PostgreSQL), cambias muy poco |

> 💬 El profe: "Aprendimos SQL para entender, pero al final es el **código** el que se va a encargar de crear las estructuras en la base de datos."

## 2. ¿Qué es un ORM?

**ORM = Object Relational Mapping** (mapeo objeto-relacional).
- Conecta tu código Python con la base de datos.
- Te deja escribir **clases de Python** que representan las tablas, y él las **traduce a SQL** (por ejemplo, `CREATE TABLE`).
- El ORM que usamos se llama **SQLAlchemy**.
- **PyMySQL** es la librería (el "driver") que le dice a SQLAlchemy **cómo hablar con MySQL**. Para PostgreSQL u Oracle se usaría otra.
- Usar librerías es "entregarle el control a un tercero". Es más rápido que escribir todo uno mismo, igual que usar Flask en vez de programar un servidor web desde cero.

---

## 3. Paso a paso (lo que hizo el profe)

### Paso 1 — Rama feature (Git Flow)
```bash
git checkout develop
git checkout -b HU001-conexion-bd     # rama "feature" con el código de la historia de usuario
```
- **No se trabaja en `main`**: `main` es producción, lo que ve el usuario final.
- `develop` es donde se juntan los cambios de los desarrolladores.
- `release` es para las pruebas (QA).
- **hotfix** es para arreglos urgentes en producción ("arreglos en caliente").

### Paso 2 — App Flask mínima (`src/app.py`) y probarla
```python
from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello, World!'

if __name__ == '__main__':
    app.run(debug=True)
```

### Paso 3 — Ambiente virtual (venv)
Es una "burbuja" donde se instalan las librerías **solo para este proyecto**. Así no chocan versiones entre proyectos.
```bash
py -m venv .venv                       # crear (el punto hace que la carpeta quede oculta)
source .venv/Scripts/activate          # activar (en Git Bash). Sabes que está activo porque aparece (.venv)
py -m pip install --upgrade pip        # actualizar pip
pip install flask sqlalchemy pymysql   # instalar librerías
pip freeze > requirements.txt          # guardar la lista de librerías
pip install -r requirements.txt        # (otra persona) instalar todo lo de la lista
cd src
flask run                              # ejecutar (hay que estar dentro de src)
```
> `requirements.txt` es **muy importante**: quien descargue tu código solo ejecuta `pip install -r requirements.txt` y queda listo.

### Paso 4 — Conexión a la base de datos (`src/models/__init__.py`)
```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import pymysql

#                     motor+driver   usuario:contraseña@servidor:puerto/base_de_datos
engine = create_engine("mysql+pymysql://root:@localhost:3306/facturapp_25t4?charset=utf8mb4", echo=True)

Session = sessionmaker(bind=engine)   # fábrica de sesiones
session = Session()                   # la sesión: la conexión "viva" para leer y guardar datos

Base = declarative_base()             # la clase "madre" de todos los modelos (tablas)
```
| Pieza | Para qué sirve |
|---|---|
| `create_engine` | Crea el **motor** de conexión a partir de la **cadena de conexión** |
| `echo=True` | Muestra en la consola el SQL que se va ejecutando (sirve para aprender y depurar) |
| `sessionmaker` / `session` | Mantiene la conexión activa para hacer consultas, insertar, etc. Viene de `sqlalchemy.orm` |
| `declarative_base` → `Base` | Permite crear **tablas como clases de Python** (los modelos heredan de `Base`) |

> En la versión más reciente del profe, los datos de conexión **no van escritos en el código**: van en un archivo **`.env`** (`DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`) y se leen con `load_dotenv()`. Así la contraseña no queda en GitHub.

### Paso 5 — Probar la conexión (`src/app.py`)
```python
from src.models import Base, engine
Base.metadata.create_all(engine)   # "conéctese y cree las tablas que falten"
```
El profe probó a propósito con MySQL **apagado** para ver el error ("no se puede conectar a localhost"). Así sabía que **sí estaba intentando conectarse**. Luego lo prendió y salió otro error ("no existe la base de datos"). Creó la base `facturapp_25t4` en phpMyAdmin y entonces **funcionó sin errores**.

### Paso 6 — Primer modelo: `src/models/categories.py`
```python
from sqlalchemy import Boolean, Column, Integer, String
from src.models import Base

class Categories(Base):                # hereda de Base → es una tabla
    __tablename__ = 'categories'       # nombre de la tabla en MySQL

    id = Column(Integer, primary_key=True)          # PK, autoincremental automático
    name = Column(String(255), nullable=False)      # VARCHAR(255) NOT NULL (obligatorio)
    description = Column(String(255), nullable=True)
    is_active = Column(Boolean, nullable=False, default=True, server_default='1')

    def __init__(self, name, description=None):     # constructor (sin id: lo pone la BD)
        self.name = name
        self.description = description
```
- `nullable=False` es lo mismo que `NOT NULL` en SQL.
- `primary_key=True` → la base de datos lo crea como `PRIMARY KEY` y `AUTO_INCREMENT`.
- **Un archivo por cada modelo/tabla.** Un compañero preguntó si podía poner todas las clases en un solo archivo. El profe respondió: "Es posible, ¿pero está bien hecho? **No**."

### Paso 7 — ¡La tabla no se creó! ¿Por qué?
Porque **`app.py` es el centro**: si un modelo no se importa en `app.py`, el sistema **no sabe que existe**.
```python
from src.models.categories import Categories   # ← con esto ya se crea la tabla
```
Al ejecutar, en la consola aparece el `CREATE TABLE categories (...)` que **generó SQLAlchemy solo**.

### Paso 8 — Subir los cambios y unirlos a develop
```bash
git add .
git commit -m "conexión a base de datos y creación de la entidad categorías"
git push origin HU001-conexion-bd
git checkout develop
git merge HU001-conexion-bd      # traer los cambios de la feature a develop
git push origin develop
```
- **Conflictos**: pasan cuando dos desarrolladores cambian **la misma línea**. Se resuelven **hablando** entre ellos, no borrando el código del otro.

---

## 4. Limitación importante: `create_all` NO modifica tablas existentes

Si agregas un campo nuevo (por ejemplo `is_active`) a un modelo cuya tabla **ya existe**, `create_all` **no** lo agrega. Para eso se necesita una **migración** (Alembic). El profe la dejó de **tarea opcional**.

**Solución rápida del profe (solo mientras no haya datos importantes):** borrar la base de datos, crearla de nuevo y volver a ejecutar. Así las tablas se crean con los campos nuevos.

> 💬 "Si escribieron dos líneas y ya no les funciona: borren y vuelvan a empezar desde lo último que sí funcionaba. Eso es prueba y error."

---

## 5. Tareas que dejó
1. **Descargar el código, ejecutarlo y hacer que cree la tabla `categories`.**
2. Después, **crear un segundo modelo** (productos o lo que sea de tu proyecto).
3. Opcional: datos **semilla** (insertar categorías iniciales) y una **migración**.
4. Llegar a la próxima clase **con dudas**.

## 6. Preguntas probables en la sustentación
- ¿Qué es un ORM? ¿Cuál usaste? → SQLAlchemy, con el driver PyMySQL.
- ¿Qué es Code First?
- ¿Dónde está la conexión a la base de datos? → `models/__init__.py` (engine, session, Base).
- ¿Cómo se crean las tablas? → `Base.metadata.create_all(engine)` en `app.py` + **importar los modelos**.
- ¿Para qué sirven el ambiente virtual y `requirements.txt`?
- ¿Qué ramas usas y por qué no trabajas en `main`?
