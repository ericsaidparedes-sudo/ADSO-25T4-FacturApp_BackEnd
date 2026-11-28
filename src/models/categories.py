from sqlalchemy import Boolean, Column, Integer, String, func

from src.models import Base, session


class Categories(Base):
    """Categorías de repuestos de refrigeración (compresores, válvulas, motores de ventilador...)."""

    __tablename__ = 'categories'

    id = Column(Integer, primary_key=True)
    name = Column(String(255), unique=True, nullable=False)    # nombre único: no puede haber dos categorías iguales
    description = Column(String(255), nullable=True)
    is_active = Column(Boolean, nullable=False, default=True, server_default='1')

    def __init__(self, name, description=None):
        self.name = name
        self.description = description

    # ---------- Consultas a la base de datos (solo el MODELO habla con la BD) ----------

    def get_paginated(page, per_page):
        """Trae solo las categorías de una página y el total de categorías."""
        categories = (
            session.query(Categories)
            .order_by(Categories.id)
            .offset((page - 1) * per_page)
            .limit(per_page)
            .all()
        )
        total = session.query(func.count(Categories.id)).scalar()
        return categories, total

    def get_by_id(id):
        """Trae una categoría por su id (o None si no existe)."""
        category = session.query(Categories).filter(Categories.id == id).first()
        return category

    def get_by_name(name):
        """Busca una categoría con exactamente ese nombre (para validar que no se repita)."""
        category = session.query(Categories).filter(Categories.name == name).first()
        return category

    def save(self):
        """Guarda una categoría nueva."""
        session.add(self)
        session.commit()
        return self

    def update(self):
        """Guarda los cambios de una categoría que ya existe."""
        session.commit()
        return self

    def __repr__(self):
        return (
            f"<Category(id={self.id}, name='{self.name}', "
            f"description='{self.description}')>"
        )
