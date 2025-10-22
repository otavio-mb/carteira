from sqlalchemy import create_engine, inspect
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
import os


load_dotenv()

user = os.getenv("USER")
password = os.getenv("PASSWORD")
host = os.getenv("HOST")
db = os.getenv("DATABASE")
port = os.getenv("PORTA")

DATABASE_URL = (
    f"postgresql://{user}:{password}@{host}:{port}/{db}?sslmode=require"
)

engine = create_engine(
    DATABASE_URL,
    )

session = sessionmaker(autocommit=False, bind=engine)

Base = declarative_base()

inspector = inspect(engine)
tables = inspector.get_table_names()

def teste_conexao():
    try:
        engine.connect()
        print("\nConexão bem-sucedida!\n")
        print(DATABASE_URL)
    except Exception as e:
        print("Falha ao conectar com o banco de dados!\n", str(e))

for table in tables:
    print(f"\nColumns in {table}:")
    for column in inspector.get_columns(table):
        print("  ", column['name'], column['type'])

if __name__ == "__main__":
    teste_conexao()