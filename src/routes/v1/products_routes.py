from flask import Blueprint, jsonify, request

from src.models.categories import Categories
from src.models.products import Products

# Blueprint versión 1: escucha las peticiones HTTP que llegan a /api/v1/products
products_bp = Blueprint('products_v1', __name__, url_prefix='/api/v1')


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


# GET /api/v1/products?page=1&per_page=10 → traer los repuestos POR PÁGINAS
@products_bp.route('/products', methods=['GET'])
def get_products():
    # Parámetros de consulta de la URL (si no llegan, se usan los valores por defecto)
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)

    errors = {}
    if page < 1:
        errors['page'] = 'Page must be 1 or greater'
    if per_page < 1 or per_page > 100:
        errors['per_page'] = 'Per page must be between 1 and 100'
    if errors:
        return validation_error_response(errors)

    products, total = Products.get_paginated(page, per_page)   # la RUTA le pide los datos al MODELO
    total_pages = (total + per_page - 1) // per_page           # división redondeando hacia arriba

    return jsonify({
        'success': True,
        'data': [product_to_json(product) for product in products],
        'meta': {
            'page': page,
            'per_page': per_page,
            'total_pages': total_pages,
            'total_products': total,
            'has_next': page < total_pages,     # ¿hay página siguiente?
            'has_prev': page > 1,               # ¿hay página anterior?
        },
    }), 200


def validate_product(data, current_product=None):
    """Valida los datos de un repuesto (se usa en el POST y en el PUT para no repetir código).

    current_product: el repuesto que se está actualizando (None si es uno nuevo).
    Devuelve (datos_limpios, errores).
    """
    name = data.get('name')
    description = data.get('description')
    price = data.get('price')
    stock = data.get('stock', 0)
    category_id = data.get('category_id')

    # Se juntan TODOS los errores y se responde una sola vez
    errors = {}

    if not name:
        errors['name'] = 'Name is required'
    elif current_product is None or name != current_product.name:
        # Solo se revisa si es nuevo o si le CAMBIARON el nombre (si es el mismo, es el mismo repuesto)
        if Products.get_by_name(name):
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

    clean_data = {
        'name': name,
        'description': description,
        'price': price,
        'stock': stock,
        'category_id': category_id,
    }
    return clean_data, errors


def validation_error_response(errors):
    """Respuesta 400 con todos los errores de validación."""
    return jsonify({
        'success': False,
        'message': 'Errors in data validation',
        'validation_errors': errors,
    }), 400


def not_found_response():
    """Respuesta 404 cuando el repuesto no existe."""
    return jsonify({'success': False, 'message': 'Product not found'}), 404


# POST /products → crear un repuesto nuevo
@products_bp.route('/products', methods=['POST'])
def post_product():
    data = request.get_json(silent=True) or {}    # lee el JSON que llega en el body

    clean_data, errors = validate_product(data)
    if errors:
        return validation_error_response(errors)

    # El MODELO se encarga de guardar en la base de datos
    new_product = Products(**clean_data)
    new_product.save()

    return jsonify({
        'success': True,
        'message': 'Product created successfully',
        'data': product_to_json(new_product),
    }), 201


# GET /products/<id> → traer UN repuesto por su id
@products_bp.route('/products/<int:id>', methods=['GET'])
def get_product(id):
    product = Products.get_by_id(id)
    if not product:
        return not_found_response()

    return jsonify({
        'success': True,
        'data': product_to_json(product),
    }), 200


# PUT /products/<id> → actualizar TODOS los datos de un repuesto
@products_bp.route('/products/<int:id>', methods=['PUT'])
def put_product(id):
    product = Products.get_by_id(id)
    if not product:
        return not_found_response()

    data = request.get_json(silent=True) or {}

    # Primero se VALIDA (comparando con el nombre actual) y después se cambian los datos
    clean_data, errors = validate_product(data, current_product=product)
    if errors:
        return validation_error_response(errors)

    product.name = clean_data['name']
    product.description = clean_data['description']
    product.price = clean_data['price']
    product.stock = clean_data['stock']
    product.category_id = clean_data['category_id']
    product.update()

    return jsonify({
        'success': True,
        'message': 'Product updated successfully',
        'data': product_to_json(product),
    }), 200
