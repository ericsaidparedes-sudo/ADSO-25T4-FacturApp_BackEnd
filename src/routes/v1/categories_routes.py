from flask import Blueprint, jsonify, request

from src.models.categories import Categories

# Blueprint versión 1: escucha las peticiones HTTP que llegan a /api/v1/categories
categories_bp = Blueprint('categories_v1', __name__, url_prefix='/api/v1')


def category_to_json(category):
    """Convierte una categoría (objeto del modelo) en un diccionario para responder en JSON."""
    return {
        'id': category.id,
        'name': category.name,
        'description': category.description,
        'is_active': category.is_active,
    }


def validate_category(data, current_category=None):
    """Valida los datos de una categoría (se usa en el POST y en el PUT).

    current_category: la categoría que se está actualizando (None si es nueva).
    Devuelve (datos_limpios, errores).
    """
    name = data.get('name')
    description = data.get('description')

    errors = {}

    if not name or not str(name).strip():
        errors['name'] = 'Name is required'
    else:
        name = str(name).strip()
        if len(name) > 255:
            errors['name'] = 'Name must be at most 255 characters'
        elif current_category is None or name != current_category.name:
            # Solo se revisa si es nueva o si le CAMBIARON el nombre
            if Categories.get_by_name(name):
                errors['name'] = 'Name must be unique'

    if description is not None and len(str(description)) > 255:
        errors['description'] = 'Description must be at most 255 characters'

    return {'name': name, 'description': description}, errors


def validation_error_response(errors):
    """Respuesta 400 con todos los errores de validación."""
    return jsonify({
        'success': False,
        'message': 'Errors in data validation',
        'validation_errors': errors,
    }), 400


def not_found_response():
    """Respuesta 404 cuando la categoría no existe."""
    return jsonify({'success': False, 'message': 'Category not found'}), 404


# GET /api/v1/categories?page=1&per_page=10 → traer las categorías POR PÁGINAS
@categories_bp.route('/categories', methods=['GET'])
def get_categories():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)

    errors = {}
    if page < 1:
        errors['page'] = 'Page must be 1 or greater'
    if per_page < 1 or per_page > 100:
        errors['per_page'] = 'Per page must be between 1 and 100'
    if errors:
        return validation_error_response(errors)

    categories, total = Categories.get_paginated(page, per_page)
    total_pages = (total + per_page - 1) // per_page

    return jsonify({
        'success': True,
        'data': [category_to_json(category) for category in categories],
        'meta': {
            'page': page,
            'per_page': per_page,
            'total_pages': total_pages,
            'total_categories': total,
            'has_next': page < total_pages,
            'has_prev': page > 1,
        },
    }), 200


# GET /api/v1/categories/<id> → traer UNA categoría por su id
@categories_bp.route('/categories/<int:id>', methods=['GET'])
def get_category(id):
    category = Categories.get_by_id(id)
    if not category:
        return not_found_response()

    return jsonify({'success': True, 'data': category_to_json(category)}), 200


# POST /api/v1/categories → crear una categoría nueva
@categories_bp.route('/categories', methods=['POST'])
def post_category():
    data = request.get_json(silent=True) or {}

    clean_data, errors = validate_category(data)
    if errors:
        return validation_error_response(errors)

    new_category = Categories(**clean_data)
    new_category.save()

    return jsonify({
        'success': True,
        'message': 'Category created successfully',
        'data': category_to_json(new_category),
    }), 201


# PUT /api/v1/categories/<id> → actualizar los datos de una categoría
@categories_bp.route('/categories/<int:id>', methods=['PUT'])
def put_category(id):
    category = Categories.get_by_id(id)
    if not category:
        return not_found_response()

    data = request.get_json(silent=True) or {}

    # Primero se VALIDA (comparando con el nombre actual) y después se cambian los datos
    clean_data, errors = validate_category(data, current_category=category)
    if errors:
        return validation_error_response(errors)

    category.name = clean_data['name']
    category.description = clean_data['description']
    category.update()

    return jsonify({
        'success': True,
        'message': 'Category updated successfully',
        'data': category_to_json(category),
    }), 200
