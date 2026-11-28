from sqlalchemy import Boolean, Column, Float, ForeignKey, Integer, String, func

from src.models import Base, session


class Products(Base):
    """Repuestos de refrigeración (compresor 1/4 HP, válvula de expansión, motor de ventilador...)."""

    __tablename__ = 'products'

    id = Column(Integer, primary_key=True)
    name = Column(String(255), unique=True, nullable=False)    # nombre único: no puede haber dos repuestos iguales
    description = Column(String(255), nullable=True)
    price = Column(Integer, nullable=False)                     # precio en pesos colombianos (sin centavos)
    stock = Column(Float, nullable=False, default=0)            # cantidad en bodega (Float: puede ser metros o litros)
    category_id = Column(Integer, ForeignKey('categories.id'), nullable=False)  # llave foránea → categories
    is_active = Column(Boolean, nullable=False, default=True, server_default='1')

    def __init__(self, name, description, price, stock, category_id):
        self.name = name
        self.description = description
        self.price = price
        self.stock = stock
        self.category_id = category_id

    # ---------- Consultas a la base de datos (solo el MODELO habla con la BD) ----------

    # Ya NO existe un get() que traiga todo: con miles de repuestos tumbaría el sistema (clase 7)
    def get_paginated(page, per_page):
        """Trae solo los repuestos de una página y el total de repuestos."""
        products = (
            session.query(Products)
            .order_by(Products.id)
            .offset((page - 1) * per_page)    # se salta los repuestos de las páginas anteriores
            .limit(per_page)                   # trae solo los de esta página
            .all()
        )
        # Cuenta solo los ids (más barato que traer todos los registros para contarlos)
        total = session.query(func.count(Products.id)).scalar()
        return products, total

    def get_by_id(id):
        """Trae un repuesto por su id (o None si no existe)."""
        product = session.query(Products).filter(Products.id == id).first()
        return product

    def get_by_name(name):
        """Busca un repuesto con exactamente ese nombre (para validar que no se repita)."""
        product = session.query(Products).filter(Products.name == name).first()
        return product

    def save(self):
        """Guarda un repuesto nuevo."""
        session.add(self)
        session.commit()
        return self

    def update(self):
        """Guarda los cambios de un repuesto que ya existe."""
        session.commit()
        return self

    def __repr__(self):
        return f"<Product(id={self.id}, name='{self.name}', price={self.price}, stock={self.stock})>"
