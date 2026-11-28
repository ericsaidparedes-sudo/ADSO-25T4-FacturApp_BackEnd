# Clase 6 — 3 de noviembre de 2026: Repaso del flujo del código, decoradores y POO

> Duración: 1 h 25 min. **No hay código nuevo**: es un repaso. Sirve mucho para la sustentación.

## ¿De qué trata la clase? (en una frase)

El profe recorre el código **desde que arranca hasta que responde**, explica qué es un **framework**, una **librería**, una **clase** y un **decorador**, y da avisos sobre la sustentación y las fechas.

---

## 1. 📌 El recorrido completo de una petición (lo que preguntará en la sustentación)

1. **Punto de inicio**: `app.py`. Todo sistema tiene uno ("como la llave del carro"). En Java se suele llamar `main`.
   - `app = Flask(__name__)` crea un **objeto** de la clase `Flask`.
   - `app.register_blueprint(...)` registra las rutas.
   - `flask run` levanta un **servidor** en una IP y un puerto (local: `127.0.0.1:5000`).
2. **La ruta** (`routes/products_routes.py`) queda **escuchando** las llamadas HTTP. Si llega `GET /products`, ejecuta `get_products()`.
3. La ruta **no habla con la base de datos**: llama al **modelo** → `Products.get()`.
4. **El modelo** (`models/products.py`) usa **SQLAlchemy**: `session.query(Products).all()`. SQLAlchemy **traduce eso a SQL** (`SELECT * FROM products`), porque MySQL no entiende Python.
5. Los datos vuelven a la ruta, que con un **`for`** arma un diccionario por cada producto y con **`jsonify`** lo convierte en **JSON**.
6. Postman (o el front) recibe el JSON.

> 💡 Truco de VS Code que mostró: **`Ctrl + clic`** (o `Alt + clic`) sobre una función, por ejemplo `Products.get_by_id`, **te lleva a donde está escrita**. Así se "navega" el código.

### En internet (para entender, no se hace en el curso)
En un servidor real, la app corre en una **IP fija**. Se compra un **dominio** (por ejemplo `facturapp.com.co`) y los servidores **DNS** traducen ese dominio a la IP.

---

## 2. Conceptos que explicó

| Concepto | Explicación del profe |
|---|---|
| **Framework** | Código que alguien hizo para resolver un problema grande. Contiene **varias librerías**. Ejemplo: **Flask** |
| **Librería** | Código para algo **más específico**. Ejemplo: **SQLAlchemy** (conectarse a bases de datos) |
| **Clase** | Una "plantilla" que modela algo de la realidad (categorías, productos...) |
| **Objeto** | Una **instancia** de la clase. Ejemplo: el producto "Compresor 1/4 HP" |
| **Atributo** | Las "variables" de la clase (`name`, `price`...) |
| **Método** | Una función **dentro** de una clase (`get`, `save`...) |
| **Función** | En `products_routes.py` **no hay clase**, así que `get_products` es una **función**, no un método |
| **Constructor** | `__init__`: inicializa el objeto con sus datos |
| **`__repr__`** | Muestra una representación del objeto (útil para depurar) |
| **Decorador** | Lo que va con **`@`** encima de una función. Cambia cómo se comporta. `@products_bp.route(...)` dice: "esta función responde a esta ruta" |

- Python **no** nació orientado a objetos (Java y .NET sí), pero lo **simula**. Por eso en el proyecto conviven **clases** (modelos) y **funciones sueltas** (rutas).
- Se pueden crear **decoradores propios**. Se van a usar en la **seguridad**: por ejemplo, un decorador que exige haber hecho **login** y que revisa el **rol**.
- **Logs** (guardar quién hizo qué y cuándo): son útiles, pero ocupan **mucho espacio**. Hay que definir un **tiempo de retención**.

---

## 3. Sobre la estructura "sancocho"

- El código del curso tiene las validaciones dentro de las rutas: es un "chorrero". Lo **correcto** sería separar en **services/** (lógica) y **validators/** (validaciones). El profe mostró un proyecto hecho con IA que lo hace así.
- Separar en más archivos **no hace el código más lento ni más rápido**: lo hace **más fácil de mantener y de hacer crecer**, "como piezas de Lego".
- **Sobre la IA**: "Úsenla, pero **léanlo**, cacharréenlo, guarden una copia de lo que funciona y **empiecen a dañarlo** para entender. Copiar y pegar lo sabemos hacer todos. Lo que vale es **entender** y **guiar a la IA** para que haga código con calidad."

---

## 4. 📌 Avisos importantes

| Aviso | Detalle |
|---|---|
| Próxima clase (4 nov) | **Paginación** y, si alcanza, el comienzo de la **autenticación** |
| Producto mínimo viable | Listo hacia el **10 u 11 de noviembre** |
| **Sustentaciones** | Desde el **17 de noviembre** hasta el **2 de diciembre**, en el horario de clase. **Solo del backend.** El front se conecta "el otro año" (guía 8) |
| Evidencias atrasadas | Plazo máximo **16 de noviembre**. Después: comité |
| Las 11 evidencias del backend | **Solo con sustentación** |
| Consejo | "Prioricen. Ahora es el **backend**." (Un aprendiz estaba gastando todo su tiempo en el front) |

## 5. Preguntas probables en la sustentación
- ¿Cuál es el punto de inicio de tu aplicación? → `app.py`
- Explica el recorrido de un `GET /products`.
- ¿Qué es un decorador? Muéstrame uno. → `@products_bp.route('/products', methods=['GET'])`
- ¿Qué diferencia hay entre una librería y un framework?
- ¿Qué diferencia hay entre una función y un método?
- ¿Quién traduce tu código Python a SQL? → SQLAlchemy (el ORM)
