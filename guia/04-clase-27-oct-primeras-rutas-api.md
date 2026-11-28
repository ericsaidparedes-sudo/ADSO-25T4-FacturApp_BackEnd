# Clase 4 — 27 de octubre de 2026: Segundo modelo (llave foránea) y primeras rutas de la API REST

> Duración: 2 h 02 min. Rama del profe: `HU1002-...` (sale de `develop`).
> No cubre evidencias todavía.

## ¿De qué trata la clase? (en una frase)

El profe crea el modelo **`Products`**, con una **llave foránea** hacia `categories`. Luego crea las primeras **rutas** (`GET /products` y `POST /products`) con un **Blueprint** de Flask, y las prueba con **Postman**. Con eso ya tiene la **C** y la **R** del CRUD.

---

## 1. Aclaración del profe: el código es simple a propósito ("deuda técnica")

- El código del curso es **básico** para que se entienda.
- Ejemplo: se usa **una sola sesión** de base de datos para todo el sistema. Si ocurre un error en la base de datos, la sesión **se queda bloqueada** ("se petaquió") y toca **reiniciar** el servidor. Lo correcto sería abrir y cerrar una sesión por cada consulta, pero eso complica el código.
- **Deuda técnica** = lo que se deja "no tan bien hecho" hoy y que después costará cambiar.
- Lo ideal sería separar: **rutas** (escuchar) → **servicios** (lógica de negocio) → **validadores** → **modelos** (base de datos). En el curso, **la lógica de negocio y las validaciones van dentro de las rutas**. Es un "sancochito", pero ya hay **separación de responsabilidades**.

---

## 2. Segundo modelo: `Products`, con llave foránea

```python
# src/models/products.py
from sqlalchemy import Boolean, Column, Float, ForeignKey, Integer, String
from src.models import Base, session

class Products(Base):
    __tablename__ = 'products'

    id = Column(Integer, primary_key=True)
    name = Column(String(255), unique=True, nullable=False)   # nombre ÚNICO (para no confundir productos)
    description = Column(String(255), nullable=True)
    price = Column(Integer, nullable=False)                    # en Colombia no se usan centavos
    stock = Column(Float, nullable=False, default=0)           # Float: puede ser 1.5 kilos
    category_id = Column(Integer, ForeignKey('categories.id'), nullable=False)  # ← LLAVE FORÁNEA
    is_active = Column(Boolean, nullable=False, default=True, server_default='1')

    def __init__(self, name, description, price, stock, category_id):
        ...

    def get():                                   # traer TODOS los productos
        products = session.query(Products).all()
        return products

    def save(self):                              # guardar ESTE producto en la base de datos
        session.add(self)
        session.commit()
        return self                              # vuelve con el id y el is_active que puso la BD
```

- `ForeignKey('categories.id')` es la **integridad referencial**: igual que `FOREIGN KEY` en SQL. Un producto **debe** pertenecer a una categoría que exista.
- El tipo de dato **depende del negocio**: ¿precio entero o decimal? ¿stock en unidades, en gramos o en kilos? **Son decisiones** que hay que poder justificar.
- **`unique=True`** en `name` hace que no pueda haber dos productos con el mismo nombre.
- Recuerda: para que la tabla se cree, hay que **importar el modelo en `app.py`**.
- Si la tabla ya existía y cambiaste el modelo → borra la base de datos y vuelve a ejecutar (o usa migraciones con **Alembic**).

> 💬 **Lo más importante:** "**El modelo solo se encarga de comunicarse con la base de datos.**" Las consultas (`session.query`, `session.add`, `session.commit`) van **en el modelo**, nunca en la ruta. El editor (Copilot) le proponía hacer la consulta en la ruta, y el profe la movió al modelo.

---

## 3. ¿Qué es una API? ¿Y una API REST?

- **API (Application Programming Interface)**: cualquier forma de "darle órdenes" a un programa. Por ejemplo, `flask run` le habla a la API de Flask, y `ls` le habla a la API del sistema operativo.
- **API REST**: una API que recibe **llamadas HTTP** (una URL más un **método**) y responde en **JSON**.
- Desde el **navegador** solo se pueden hacer **GET**. Para **POST, PUT y DELETE** se necesita un formulario o un **cliente** como **Postman**.

### JSON
Son pares **llave: valor**. Una lista de registros es un **arreglo** `[...]`:
```json
[
  {"id": 1, "name": "Compresor 1/4 HP", "price": 250000},
  {"id": 2, "name": "Válvula de expansión", "price": 80000}
]
```
- Los textos van **entre comillas dobles**. Los números van **sin comillas**.

---

## 4. Primera ruta: `src/routes/products_routes.py`

```python
from flask import Blueprint, jsonify, request
from src.models.products import Products

products_bp = Blueprint('products', __name__)      # "bp" = Blueprint (estándar del profe)

@products_bp.route('/products', methods=['GET'])
def get_products():
    products = Products.get()                      # la RUTA le pide al MODELO
    return jsonify([{                              # convierte la respuesta a JSON
        'id': p.id, 'name': p.name, 'description': p.description,
        'price': p.price, 'stock': p.stock,
        'category_id': p.category_id, 'is_active': p.is_active,
    } for p in products])

@products_bp.route('/products', methods=['POST'])
def post_product():
    data = request.get_json()                      # lee el JSON que llega en el body
    name = data.get('name')
    price = data.get('price')
    category_id = data.get('category_id')
    if not name or not price or not category_id:   # VALIDACIÓN básica
        return jsonify({'error': 'Missing required fields'}), 400
    new_product = Products(name, data.get('description'), price,
                           data.get('stock', 0), category_id)
    new_product.save()                             # el MODELO guarda
    return jsonify({...datos del producto...}), 201   # 201 = creado
```

### Estándares de nombres (el profe insistió)
- La carpeta `routes/` lleva su `__init__.py` para que sea un **módulo**.
- Archivo: **`<entidad>_routes.py`** (por ejemplo `products_routes.py`). Así se ve rápido que es una ruta. A los modelos no se les pone sufijo.
- Variable: **`<entidad>_bp`**.
- **El endpoint lleva el nombre de la entidad**: `/products`. Así cualquier desarrollador adivina `GET /products` y `POST /products` sin leer documentación.
- **La URL es la misma** para GET y POST. **Lo que cambia es el método.**

### Registrar la ruta en `app.py` (si no, sale 404 "Not Found")
```python
from src.routes.products_routes import products_bp
app.register_blueprint(products_bp)
```
Igual que con los modelos: **si no está registrado en `app.py`, el sistema no lo ve.**

```bash
flask run --debug      # se reinicia solo cada vez que guardas un cambio
```

---

## 5. Postman

1. Crea una **colección**, por ejemplo `Test FacturApp`, y adentro una carpeta `products`.
2. **Create new product**: método **POST**, URL `http://127.0.0.1:5000/products`, en **Body → raw → JSON**:
   ```json
   {
     "name": "Tenis Nike azules talla 10",
     "description": "Tenis Nike azules talla 10",
     "price": 250000,
     "stock": 20,
     "category_id": 1
   }
   ```
3. **Get all products**: método **GET**, la misma URL y sin body.
4. Para compartir la colección: clic derecho → **Export** → guárdala en la carpeta `postman/` del proyecto.

- Si haces POST **sin body**, responde **415 Unsupported Media Type**.
- `category_id` es un **número** (el id de la categoría), no el nombre. Eso es lo que guarda la llave foránea.

### Códigos de respuesta HTTP
| Rango | Significado | Ejemplos |
|---|---|---|
| **2xx** | Todo bien | **200** OK, **201** Creado, 204 Sin contenido |
| 3xx | Redirección | |
| **4xx** | Error **del cliente** (envió algo mal) | **400** Datos incorrectos, **404** No encontrado, 415 |
| **5xx** | Error **del servidor** | **500** Error interno |

---

## 6. Errores que el profe mostró a propósito

1. **Falta un campo obligatorio** → error **controlado**: `400 {"error": "Missing required fields"}` ✅
2. **Nombre repetido** → error **NO controlado**: lo revienta MySQL (`Duplicate entry`), sale un error feo y **la sesión queda bloqueada** hasta reiniciar ❌. También el id **se salta un número** (el autoincremento se consumió).

### 📌 Tarea que dejó (y que DEBE ir en el proyecto)
> "Crear en el **modelo** algo como `get_product_by_name` y, en la **ruta**, una validación que, si el nombre ya existe, responda un error controlado: **'nombre duplicado'**. ¡Pero la consulta a la base de datos va en el modelo, no en la ruta!"

Además: **"esto de las validaciones es lo más importante"** y **"depende de las reglas del negocio"**.

---

## 7. Cómo queda el CRUD

| Letra | Operación | Método | Estado al terminar la clase |
|---|---|---|---|
| **C** | Create (crear) | POST | ✅ |
| **R** | Read (leer) | GET | ✅ |
| U | Update (actualizar) | PUT | ⏳ |
| D | Delete (eliminar) | DELETE → en realidad un **borrado lógico** (`is_active = 0`) | ⏳ |

**Tarea**: copiar el mismo patrón para **categorías** (`categories_routes.py`) y crear el modelo y las rutas de **clientes**.

---

## 8. ¿Cómo queda en MI proyecto?
| Profe | Mi proyecto |
|---|---|
| `Products` (tenis, leche...) | `Products` = **repuestos** (compresores, válvulas, motores de ventilador...) |
| `Categories` (calzado...) | `Categories` = **categorías de repuestos** |
| `price` entero | Precio del repuesto (entero, en pesos colombianos) |
| `stock` Float | **Cantidad** en bodega (puede ser decimal si se mide en metros o litros) |
| Validar nombre duplicado | No puede haber dos repuestos con el mismo nombre |

## 9. Preguntas probables en la sustentación
- ¿Qué es un Blueprint y dónde lo registras?
- ¿Por qué la consulta a la base de datos está en el modelo y no en la ruta?
- ¿Qué diferencia hay entre GET y POST si la URL es la misma?
- ¿Qué es JSON? ¿Qué es `jsonify` y qué es `request.get_json()`?
- ¿Qué significan 200, 201, 400 y 404?
- ¿Qué es una llave foránea y cómo se define en SQLAlchemy?
- ¿Qué validaciones tiene tu backend?
