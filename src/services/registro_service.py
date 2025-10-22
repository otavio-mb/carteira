from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from src.models.registro import Registro
from src.schemas.schema import RegistroCreate

def create(db: Session, registro: RegistroCreate):
    db_registro = Registro(**registro.model_dump())
    db.add(db_registro)
    db.commit()
    db.refresh(db_registro)
    return db_registro

def lista_tipo_gasto(db: Session):
    return db.query(Registro).all()