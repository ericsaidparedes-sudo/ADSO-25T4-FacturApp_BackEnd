from flask import Flask

from models import Base, engine
from models.categories import Categories  # noqa: F401  (registra el modelo para que se cree su tabla)
from models.products import Products  # noqa: F401
from routes.products_routes import products_bp

app = Flask(__name__)

# Crea en MySQL las tablas de los modelos que no existan todavía
Base.metadata.create_all(engine)

# Registra las rutas (Blueprints). Si una ruta no se registra aquí, responde 404
app.register_blueprint(products_bp)


@app.route('/')
def hello_world():
    return 'Hello, World!'


if __name__ == '__main__':
    app.run(debug=True)
