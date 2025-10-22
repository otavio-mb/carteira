from sqlalchemy import Integer, Column, String
from sqlalchemy.orm import relationship as relship
from src.connection import Base

class TipoGasto(Base):
    __tablename__ = "tipo_gasto"

    id = Column(Integer, primary_key=True, autoincrement=True)
    descricao = Column(String(50), nullable=False)

    registro = relship("Registro", back_populates="tipo_gasto", cascade="all, delete-orphan")

