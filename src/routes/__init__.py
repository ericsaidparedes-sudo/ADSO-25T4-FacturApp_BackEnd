from src.routes.v1.categories_routes import categories_bp
from src.routes.v1.products_routes import products_bp


def register_routes(app):
    """Registra todas las rutas (Blueprints) de la API. Si una ruta no se registra aquí, responde 404."""
    app.register_blueprint(categories_bp)
    app.register_blueprint(products_bp)
