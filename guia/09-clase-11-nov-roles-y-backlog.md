# Clase 9 — 11 de noviembre de 2026: Roles, permisos y el backlog del Sprint 1

> Duración: 1 h 15 min. Rama del profe: `BF1001-reparar-decorados` (BF = *bug fix*, arreglo de error).
> **Última clase con código del profe.** De aquí en adelante, cada aprendiz desarrolla sus historias de usuario.

## ¿De qué trata la clase? (en una frase)

El profe (con ayuda de Claude, una IA) **termina el login**: arregla `token_required`, crea el decorador **`@role_required`**, agrega el rol **PENDING** y la ruta para que un ADMIN **asigne roles**. Además entrega el **documento de historias de usuario HU2001 a HU2007**, que es lo que cada aprendiz debe hacer.

---

## 1. El profe usó IA conectada a GitHub (y lo explicó)

- Conectó Claude a su repositorio y le pidió **analizar el código** y **escribir las historias de usuario**.
- **Advertencia del profe:** "**No conecten la IA a código privado de una empresa**. Podría filtrarse y meterse en un problema legal."
- El código que hizo la IA quedó **marcado** con el comentario `NCFC` (*New Code From Claude*), y el commit aparece **a nombre de Claude**, para que se sepa qué hizo la IA.
- 💬 "Úsenla, pero **traten de hacer al menos 1 o 2 historias ustedes solos**. El resto apóyense en la IA, **pero lean y entiendan** el código antes de la sustentación."

## 2. Lo que arregló y agregó

| Cambio | Explicación |
|---|---|
| `token_required` arreglado | Guarda el usuario en **`g.current_user`** (el objeto `g` de Flask vive solo durante la petición). La función de la ruta **no recibe parámetros extra** |
| **`@role_required(Role.ADMIN, Role.SELLER)`** | Nuevo decorador: deja pasar solo a los roles indicados. Si no → **403** "You do not have permission to perform this action" |
| Rol **PENDING** | Quien se registra queda **PENDING** y recibe 403 en todo, hasta que un ADMIN le asigne un rol. Así nadie se registra como ADMIN enviando `"role": "ADMIN"` |
| **`PUT /api/v1/users/<id>/role`** | Un ADMIN asigna `ADMIN` o `SELLER`. Un ADMIN **no puede cambiar su propio rol** |
| El **primer ADMIN** | No se puede crear por la API (nadie tendría permiso). Se pone en la base de datos: `UPDATE users SET role = 'ADMIN' WHERE email = '...';` |
| Enum | `Role` es un **enumerable**: solo existen esos valores. Lo valida **la aplicación**, no la base de datos |

### El orden de los decoradores IMPORTA
```python
@products_bp.route('/products', methods=['POST'])   # 1. la ruta
@token_required                                       # 2. ¿tiene token? (401)
@role_required(Role.ADMIN)                            # 3. ¿tiene el rol? (403)
def post_products(): ...
```

> ⚠️ El profe aclaró que poner los roles "quemados" en cada ruta **no es lo ideal** para producción (cada cambio obliga a tocar el código). Lo correcto sería leerlos de un archivo o de la base de datos. Para el curso está bien así.

### Postman: el token en la carpeta
En la carpeta de la colección → **Authorization → Bearer Token**, y en cada petición → **Inherit from parent**. Así el token se pone **una sola vez**.

---

## 3. 📌 El backlog: qué debe hacer cada aprendiz

| HU | Nombre | ¿Obligatoria? |
|---|---|---|
| HU2001 | Corregir la actualización de productos (no dejar cambios a medias) | Opcional (reto) |
| HU2002 | Corregir las validaciones al crear productos (precio 0 válido, categoría que no existe) | Opcional (reto) |
| **HU2003** | **Clientes** (crear, listar, consultar, actualizar, desactivar) | ✅ Obligatoria |
| **HU2004** | **Facturas**: crear y consultar | ✅ Obligatoria |
| **HU2005** | **Agregar productos a una factura** (descuenta stock, suma al total) | ✅ Obligatoria |
| **HU2006** | **Cambiar cantidad o quitar** productos de una factura | ✅ Obligatoria |
| **HU2007** | **Completar, modificar y cancelar** facturas (cancelar devuelve el stock) | ✅ Obligatoria |

### Las 4 reglas de calidad del documento
| Regla | Significado |
|---|---|
| **R1** Validar primero, asignar después | No tocar el objeto hasta que no haya errores. Con una sola sesión, un cambio a medias se guarda en la siguiente petición |
| **R2** Obligatorio ≠ cero | En números, "obligatorio" se revisa con `is None`, **nunca** con `if not valor` (el 0 es un valor válido) |
| **R3** Verificar llaves foráneas antes de guardar | Todo `*_id` se busca con `get_by_id`. Si no existe → 400 `'<campo> does not exist'` |
| **R4** Un solo commit al final | Si cambian varias tablas (detalle, stock, total), se guardan todas juntas |

### Orden de las respuestas de error
**401** (sin token) → **403** (sin permiso) → **404** (no existe) → **409** (factura completada o cancelada) → **400** (datos mal)

### El error que el profe encontró en el documento de la IA
La IA había puesto el **teléfono y la dirección** del cliente como **opcionales**. El profe preguntó por qué eso es un error: **en Colombia, la factura de la DIAN exige esos datos**. Lo corrigió a obligatorio. **Lección: hay que revisar lo que genera la IA con las reglas del negocio real.**

---

## 4. ¿Cómo quedó en MI proyecto?

| Documento del profe | Mi proyecto (Postobón) |
|---|---|
| Clients | **Contratistas** (empresas o técnicos que reciben los repuestos) |
| Invoices (facturas) | **Remisiones**: la entrega de repuestos a un contratista |
| InvoiceDetails | **Repuestos de la remisión** (cuáles y cuántos) |
| SELLER (vendedor) | **Oficina radicadora** (registra las entregas) |
| ADMIN | **Administrador** (gestiona repuestos, categorías, contratistas y usuarios) |
| Descontar stock al vender | **Descontar del inventario** al entregar repuestos |

✅ En mi backend están hechas **todas** las historias, **HU2001 a HU2007**, y probadas con los escenarios del documento (47 de 47 pruebas).

## 5. Preguntas probables en la sustentación
- ¿Dónde se valida el rol? → En `src/utils/auth.py`, función `role_required`. Se usa como decorador en cada ruta.
- ¿Qué pasa si un usuario PENDING intenta algo? → 403.
- ¿Cómo se crea el primer administrador? → Con un `UPDATE` en la base de datos.
- ¿Qué es `g.current_user`?
- ¿Por qué el orden de los decoradores importa?
