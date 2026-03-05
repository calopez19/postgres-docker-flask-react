from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship, declarative_base
from datetime import datetime

Base = declarative_base()

class Usuario(Base):
    __tablename__ = 'usuarios'
    
    id = Column(Integer, primary_key=True)
    nombre = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    
    # Relación: Un usuario puede tener muchos gastos
    gastos = relationship("Gasto", back_populates="autor")

class Categoria(Base):
    __tablename__ = 'categorias'
    
    id = Column(Integer, primary_key=True)
    nombre = Column(String(50), unique=True, nullable=False) # Ej: "Comida", "Ocio"
    
    gastos = relationship("Gasto", back_populates="categoria")

class Gasto(Base):
    __tablename__ = 'gastos'
    
    id = Column(Integer, primary_key=True)
    monto = Column(Float, nullable=False)
    descripcion = Column(String(200))
    fecha = Column(DateTime, default=datetime.utcnow)
    
    # Llaves foráneas (Conexiones)
    usuario_id = Column(Integer, ForeignKey('usuarios.id'))
    categoria_id = Column(Integer, ForeignKey('categorias.id'))
    
    # Relaciones para acceder fácilmente: gasto.autor.nombre
    autor = relationship("Usuario", back_populates="gastos")
    categoria = relationship("Categoria", back_populates="gastos")