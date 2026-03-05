from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Usuario, Categoria, Gasto

# Configuración (Usa la contraseña que pusiste en el comando de Docker)
URL_CONEXION = "postgresql://postgres:secreto@db-postgres:5432/postgres"
engine = create_engine(URL_CONEXION)
Session = sessionmaker(bind=engine)
session = Session()

def inicializar_db():
    # Esto lee models.py y crea las tablas en Postgres si no existen
    Base.metadata.create_all(engine)
    print("✅ ¡Tablas creadas con éxito en Docker!")

if __name__ == "__main__":
    inicializar_db()