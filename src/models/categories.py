from sqlalchemy import Boolean, Column, Integer, String

from models import Base


class Categories(Base):
    """Categorías de repuestos de refrigeración (compresores, válvulas, motores de ventilador...)."""

    __tablename__ = 'categories'

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    description = Column(String(255), nullable=True)
    is_active = Column(Boolean, nullable=False, default=True, server_default='1')

    def __init__(self, name, description=None):
        self.name = name
        self.description = description

    def __repr__(self):
        return (
            f"<Category(id={self.id}, name='{self.name}', "
            f"description='{self.description}')>"
        )
