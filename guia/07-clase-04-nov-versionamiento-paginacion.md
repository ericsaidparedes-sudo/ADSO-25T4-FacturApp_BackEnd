# Clase 7 — 4 de noviembre de 2026: Versionar las rutas (/api/v1), registrar rutas y paginación

> Duración: 1 h 10 min.

## ¿De qué trata la clase? (en una frase)

El profe **versiona las rutas** (`/products` pasa a ser `/api/v1/products`), mueve el **registro de rutas** a `routes/__init__.py`, convierte la ruta `/` en un **health check** y **pagina** el listado de productos para no traer un millón de registros de golpe.

---

## 1. Versionar la API: `/api/v1/...`

- **`/api`** es un prefijo estándar (no obligatorio). Indica que te estás comunicando con la **interfaz del sistema**.
- **`/v1`** es la **versión**. Ejemplo del profe: recursos humanos consume el "reporte de ventas" **v1**, y la DIAN pide uno parecido pero con otros parámetros, que sería la **v2**. Así conviven versiones distintas sin romper a nadie.

**Cambios en la estructura:**
```
src/routes/
├── __init__.py          ← aquí se REGISTRAN todas las rutas
└── v1/
    ├── __init__.py      ← para que v1 sea un módulo (doble guion bajo: __init__)
    └── products_routes.py
```
**El prefijo se pone en el Blueprint:**
```python
products_bp = Blueprint('products_v1', __name__, url_prefix='/api/v1')
```
- El nombre `'products_v1'` evita que choquen dos Blueprints con el mismo nombre cuando exista una v2.
- Ahora la URL es **`/api/v1/products`**. La vieja `/products` responde **404**, así que **hay que actualizar Postman**.

> 💡 Al mover el archivo a `v1/`, VS Code **actualizó solo** las importaciones.

## 2. Registrar las rutas en `routes/__init__.py` (no en `app.py`)

```python
# src/routes/__init__.py
from src.routes.v1.products_routes import products_bp

def register_routes(app):
    app.register_blueprint(products_bp)
```
```python
# src/app.py
from src.routes import register_routes
register_routes(app)
```
⚠️ "Hay muchos archivos que se llaman `__init__.py`: tengan cuidado de escribir en el **de routes**." Al profe le pasó en clase.

## 3. Health check: la ruta `/`

```python
@app.route('/')
def health():
    return jsonify({'success': True, 'message': 'API is running'}), 200
```
Sirve para saber si el backend "está vivo".

- **Código en desuso**: el profe dijo que, cuando los modelos ya se usan desde las rutas, los `import` de modelos en `app.py` **sobran** y "uno debe limpiar el código que esté en desuso".

---

## 4. Probar toda la colección de una vez (Postman)

- Clic derecho en la carpeta → **Run** ejecuta **todas** las peticiones seguidas. Es "una especie de **prueba automatizada**": si cambio algo y todo sigue respondiendo bien, el cambio no dañó nada.
- Problema: el POST falla la segunda vez porque el nombre se repite. Se resuelve con **variables y scripts** que generan un número autoincremental. Eso se verá "el otro año" en **pruebas**.

---

## 5. Paginación

**¿Por qué?** Si hay un millón de productos, traerlos todos **ralentiza la base de datos**, la red, el computador, y gasta los **datos del celular** del usuario. Es mejor que el **backend** entregue la información **por páginas**.

**Decisión del profe:** **eliminar `get()`** (traer todo) de productos, para que nadie pueda tumbar el sistema, y dejar solo **`get_paginated`**. En una tabla pequeña como **categorías** (nunca tendrá un millón) sí se podría dejar un "traer todo".

### Modelo
```python
from sqlalchemy import func

def get_paginated(page, per_page):
    products = (session.query(Products)
                .offset((page - 1) * per_page)    # se salta los de las páginas anteriores
                .limit(per_page)                   # trae solo los de esta página
                .all())
    # Contar SOLO los ids (más barato que traer todos los registros para contarlos)
    total = session.query(func.count(Products.id)).scalar()
    return products, total                         # devuelve DOS cosas (una tupla)
```

### Ruta
```python
@products_bp.route('/products', methods=['GET'])
def get_products():
    page = request.args.get('page', 1, type=int)          # ?page=2
    per_page = request.args.get('per_page', 3, type=int)   # ?per_page=5
    products, total = Products.get_paginated(page, per_page)
    total_pages = (total + per_page - 1) // per_page       # redondea hacia arriba
    return jsonify({
        'data': [ ...productos... ],
        'meta': {
            'page': page, 'per_page': per_page,
            'total_pages': total_pages, 'total_products': total,
            'has_next': page < total_pages,    # ¿hay página siguiente?
            'has_prev': page > 1,              # ¿hay página anterior?
        },
    }), 200
```
- `page` y `per_page` llegan como **parámetros de consulta** en la URL: `GET /api/v1/products?page=3&per_page=4`.
- Si no se envían, se usan **valores por defecto**.
- `meta` le sirve al **front** para dibujar los botones de páginas (1, 2, 3, siguiente, anterior).
- ⚠️ En clase le falló porque escribió `/products/?page=...`, **con `/` antes del `?`**. Va **sin** esa barra.
- Si quieres **filtros** (por ejemplo por categoría: `&category_id=1`), se agrega otro parámetro y se filtra en el modelo. Es opcional.

---

## 6. Tareas y lo que viene
| Qué | Detalle |
|---|---|
| **Tarea (muy recomendada)** | Hacer **lo mismo para categorías**: crear, traer todas (paginado), traer por id, actualizar y validar que el **nombre no se repita** (`get_by_name`). "Si lo logran, ya van a mitad de camino para clientes y facturas" |
| Próxima clase | **DELETE lógico**: no se borra el registro, se cambia **`is_active` a 0**, y las consultas solo traen los **activos** |
| Próxima clase | **Autenticación**: sin usuario y contraseña no se entra a nada (JWT) |

## 7. Preguntas probables en la sustentación
- ¿Por qué tus rutas tienen `/api/v1`?
- ¿Dónde registras las rutas? → `register_routes(app)` en `routes/__init__.py`
- ¿Por qué paginas? ¿Cómo calculas el total de páginas?
- ¿Por qué cuentas solo los ids?
- ¿Qué significan `has_next` y `has_prev`?
