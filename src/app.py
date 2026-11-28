from flask import Flask, jsonify

from src.models import Base, engine
from src.routes import register_routes   # al importar las rutas también se importan los modelos que usan

app = Flask(__name__)

# Crea en MySQL las tablas de los modelos que no existan todavía
Base.metadata.create_all(engine)

# Registra todas las rutas (están en src/routes/__init__.py)
register_routes(app)


# Health check: sirve para saber si la API está funcionando
@app.route('/')
def health():
    return jsonify({'success': True, 'message': 'API is running'}), 200


if __name__ == '__main__':
    app.run(debug=True)
