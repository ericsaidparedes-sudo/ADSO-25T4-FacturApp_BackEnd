# Clase 5 — 28 de octubre de 2026: Respuestas ordenadas, validaciones, GET por ID y PUT

> Duración: 1 h 45 min.
> Esta clase es **clave**: el profe explica **cómo va a ser la sustentación**, **qué debe tener el proyecto** y **qué te toca hacer a ti**.

## ¿De qué trata la clase? (en una frase)

El profe mejora `products`: **respuestas de error ordenadas**, **validaciones que juntan todos los errores**, **traer un producto por ID** (`GET /products/<id>`), **actualizarlo** (`PUT /products/<id>`) y validar que el **nombre no se repita**.

---

## 1. 📌 La sustentación (lo que dijo el profe)

| Tema | Lo que dijo |
|---|---|
| Fechas | Código listo hacia el **10 de nov**, dudas el **11 de nov**, **sustentaciones el 17 y 18 de nov** (en el horario de clase) |
| ¿Cómo? | En la sesión de Teams **levantas la mano** y te pasa a una sala individual |
| Duración | **10 a 15 minutos** |
| ¿Dónde corre el proyecto? | **En tu computador (local)**: el backend funcionando y la base de datos encendida |
| Qué debes tener **abierto antes** | VS Code con el código, el **backend corriendo**, **MySQL encendido**, la **colección de Postman ya creada** y **phpMyAdmin o Workbench** para mostrar que los datos se guardan |
| ¿Qué pregunta? | "**¿Cómo entra la solicitud? ¿Cómo se conecta con la base de datos? ¿Dónde está el código que hace tal cosa?**" Pregunta **dónde están las cosas**, no la explicación línea por línea |
| Si algo falla | Se corrige y se hace **otra sustentación** |
| Evidencias | **Sin sustentación no se reciben.** Son 11 evidencias (AA2 a AA5 de GA7-220501096). Si las cargas antes de sustentar, te pone **D** |
| Si no puedes en ese horario | Solo por **trabajo**: le escribes por WhatsApp con una **certificación laboral** |

> 💬 "La sustentación no es para rajarlos. Con dos preguntitas yo sé si usted lo hizo o si, aunque se ayudó con IA, entiende lo que hace ese código. **Eso es lo que me interesa.**"

---

## 2. 📌 ¿Qué debe tener el proyecto? (el "producto mínimo viable")

| Parte | ¿Quién la hace? |
|---|---|
| `categories` y `products` (con validaciones, paginación y búsqueda por nombre) | El profe |
| `users`: **login** con usuario y contraseña → el sistema entrega un **token** → con ese token se usan los demás servicios | El profe |
| **2 roles**: **vendedor** (solo factura) y **administrador** (crea productos, categorías y clientes; no factura) | El profe explica cómo |
| **Clientes, facturas y detalle de factura** (modelo + rutas + validaciones + permisos) | **TÚ** ("es copiar el patrón y cambiar los nombres y los campos") |
| Registro de usuarios | **No** se hace. Los usuarios se crean **directamente en la base de datos** |

Además: **validaciones** de datos, **paginación** en los listados y **seguridad**: sin login no se puede entrar a nada, y cada rol solo puede hacer lo suyo.

---

## 3. Respuestas de error ordenadas

Antes: `{"error": "Missing required fields"}`. Ahora:
```json
{
  "success": false,
  "message": "Errors in data validation",
  "validation_errors": {
    "name": "Name is required",
    "price": "Price is required"
  }
}
```
- `success` dice si la petición salió bien o no.
- `message` es un mensaje general.
- `validation_errors` dice **qué campo** falló y **por qué**. Así el **front** puede mostrar el mensaje justo debajo de cada campo.

## 4. Validaciones que juntan TODOS los errores

**Problema**: si cada validación hace `return`, el sistema solo avisa **un** error a la vez. Así hay que enviar, corregir y volver a enviar varias veces, lo que significa **más tráfico de red**.

**Solución** (la propuso un compañero en clase): guardar los errores en un **diccionario** y responder **una sola vez** al final:
```python
errors = {}

if not name:
    errors['name'] = 'Name is required'

if price is None:
    errors['price'] = 'Price is required'
else:
    try:
        price = float(price)               # "casteo": convertir a número
        if price < 0:
            errors['price'] = 'Price must be a non-negative number'
    except (ValueError, TypeError):        # si llegó texto como "doscientos mil"
        errors['price'] = 'Price must be a valid number'

if not category_id:
    errors['category_id'] = 'Category is required'

if errors:                                 # si hubo al menos un error
    return jsonify({'success': False,
                    'message': 'Errors in data validation',
                    'validation_errors': errors}), 400
```
- **Solo se validan los campos obligatorios** (`nullable=False` en el modelo). `description` es opcional y no se valida.
- **`try / except`** se usa **solo cuando no hay otra forma** de validar (por ejemplo, convertir un texto a número). "No es el diablo, pero no se debe usar para todo."
- ⚠️ **Nunca debe llegarle al usuario un error no controlado.** Además de verse feo, **muestra el SQL interno**, y eso le sirve a un hacker para conocer el sistema por dentro.

> 💬 "Esto es **uno de los puntos más importantes del desarrollo**: validar los datos que van a entrar al sistema. Si dejo entrar basura, el sistema se daña."

---

## 5. Traer un producto por ID: `GET /products/<id>`

**Modelo** (`models/products.py`):
```python
def get_by_id(id):
    product = session.query(Products).filter(Products.id == id).first()   # consulta FILTRADA
    return product
```
**Ruta** (`routes/products_routes.py`):
```python
@products_bp.route('/products/<int:id>', methods=['GET'])
def get_product(id):
    product = Products.get_by_id(id)
    if not product:
        return jsonify({'success': False, 'message': 'Product not found'}), 404   # 404 = no existe
    return jsonify({...datos del producto...}), 200
```
- La URL es la misma que antes, pero con el **id al final**: `/products/1`.
- `.first()` trae **uno solo**: el id es llave primaria y no se repite.

## 6. Actualizar: `PUT /products/<id>`

- **PUT** = se envían **todos** los datos del registro (cambien o no). **PATCH** = se envían **solo algunos** (por ejemplo, cambiar solo la contraseña).
- Para el ejemplo, el profe usa **PUT**.

**Modelo**:
```python
def update(self):
    session.commit()      # el objeto ya está en la sesión: solo se confirman los cambios
    return self
```
**Ruta**: busca el producto por id (si no existe → **404**), **valida** igual que en el POST, cambia los campos (`product.name = name`, ...) y llama `product.update()`.
- **No se envía el `id` en el body**: el id **no se puede modificar**. Va en la URL.

## 7. Validar que el nombre NO se repita (la tarea de la clase anterior, resuelta)

**Modelo**:
```python
def get_by_name(name):
    return session.query(Products).filter(Products.name == name).first()
```
**En el POST**:
```python
if name and Products.get_by_name(name):
    errors['name'] = 'Name must be unique'
```
**En el PUT** la lógica es más compleja:
- Si el nombre **no cambió** → no hay que validar (es el mismo producto).
- Si **cambió** → hay que revisar que **ningún otro** producto tenga ese nombre.
```python
if name and name != product.name:          # ¡comparar ANTES de cambiar product.name!
    if Products.get_by_name(name):
        errors['name'] = 'Name must be unique'
```
> ⚠️ En clase al profe **le falló** porque hizo la validación **después** de cambiar los datos del producto. **El orden importa**: primero se valida y después se asignan los datos.

---

## 8. Tareas que dejó
1. **Ejecutar el código** y probar con Postman. **"Lleguen con dudas."**
2. (Opcional, buena práctica, principio DRY) Las validaciones del POST y del PUT **se repiten**. Sácalas a una **función** o a una carpeta **`validators/`**.
3. Practicar con una API pública de ejemplo: https://dummyjson.com (el profe compartió una colección de Postman con un **ambiente** y la variable `base_url`).
4. Empezar a crear **tus** módulos con el mismo patrón.

## 9. ¿Cómo queda en MI proyecto?
| Profe (facturación) | Mi proyecto (repuestos Postobón) |
|---|---|
| Rol **administrador**: crea productos, categorías y clientes | **Admin**: gestiona categorías, repuestos y contratistas |
| Rol **vendedor**: solo factura | **Oficina**: crea las **solicitudes / entregas** de repuestos |
| **Clientes** (tarea del aprendiz) | **Contratistas** (`clients`) |
| **Factura** (tarea del aprendiz) | **Solicitud / entrega** de repuestos a un contratista |
| **Detalle de factura** (tarea del aprendiz) | **Detalle**: qué repuesto y cuántas unidades |

## 10. Preguntas probables en la sustentación
- ¿Qué diferencia hay entre PUT y PATCH?
- ¿Por qué tu validación junta todos los errores y no responde uno por uno?
- ¿Dónde validas que el nombre no se repita? ¿Por qué en el PUT es distinto que en el POST?
- ¿Qué pasa si te mandan texto en el precio?
- ¿Qué devuelve tu API si el producto no existe? → **404**
