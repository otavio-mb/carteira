from sqlalchemy import Column, Integer, DateTime, ForeignKey, Text, Float
from sqlalchemy.orm import relationship as relship
from datetime import datetime
from src.connection import Base

class Registro(Base):
    __tablename__ = "registro"

    id = Column(Integer, primary_key=True, autoincrement=True)
    # FIXME: possivel erro no datetime
    dt_hr_gasto = Column(DateTime, default=datetime.now)
    vlr_gasto = Column(Float, nullable=False)
    observacao = Column(Text)

    fk_tipo_gasto = Column(Integer, ForeignKey('tipo_gasto.id'))

    tipo_gasto = relship('TipoGasto', back_populates='registros')