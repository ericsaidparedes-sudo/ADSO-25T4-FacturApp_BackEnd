from flask import Blueprint, jsonify, request

from src.models.categories import Categories
from src.models.products import Products

# Blueprint: escucha las peticiones HTTP que llegan al endpoint /products
products_bp = Blueprint('products', __name__)


def product_to_json(product):
    """Convierte un repuesto (objeto del modelo) en un diccionario para responder en JSON."""
    return {
        'id': product.id,
        'name': product.name,
        'description': product.description,
        'price': product.price,
        'stock': product.stock,
        'category_id': product.category_id,
        'is_active': product.is_active,
    }


# GET /products → traer todos los repuestos
@products_bp.route('/products', methods=['GET'])
def get_products():
    products = Products.get()                      # la RUTA le pide los datos al MODELO
    return jsonify({
        'success': True,
        'data': [product_to_json(product) for product in products],
    }), 200


# POST /products → crear un repuesto nuevo
@products_bp.route('/products', methods=['POST'])
def post_product():
    data = request.get_json(silent=True) or {}    # lee el JSON que llega en el body

    name = data.get('name')
    description = data.get('description')
    price = data.get('price')
    stock = data.get('stock', 0)
    category_id = data.get('category_id')

    # ---------- Validaciones: se juntan TODOS los errores y se responde una sola vez ----------
    errors = {}

    if not name:
        errors['name'] = 'Name is required'
    elif Products.get_by_name(name):               # el nombre no se puede repetir
        errors['name'] = 'Name must be unique'

    if price is None:
        errors['price'] = 'Price is required'
    else:
        try:
            price = int(price)
            if price < 0:
                errors['price'] = 'Price must be a non-negative number'
        except (ValueError, TypeError):
            errors['price'] = 'Price must be a valid number'

    try:
        stock = float(stock)
        if stock < 0:
            errors['stock'] = 'Stock must be a non-negative number'
    except (ValueError, TypeError):
        errors['stock'] = 'Stock must be a valid number'

    if not category_id:
        errors['category_id'] = 'Category is required'
    elif not Categories.get_by_id(category_id):    # la categoría debe existir (llave foránea)
        errors['category_id'] = 'Category does not exist'

    if errors:
        return jsonify({
            'success': False,
            'message': 'Errors in data validation',
            'validation_errors': errors,
        }), 400

    # ---------- Guardar: el MODELO se encarga de la base de datos ----------
    new_product = Products(name, description, price, stock, category_id)
    new_product.save()

    return jsonify({
        'success': True,
        'message': 'Product created successfully',
        'data': product_to_json(new_product),
    }), 201
