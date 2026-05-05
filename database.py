from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1. Cria o arquivo do banco de dados (SQLite é só um arquivo local)
SQLALCHEMY_DATABASE_URL = "sqlite:///./estoque.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# 2. Define a tabela de Produtos
class Produto(Base):
    __tablename__ = "produtos"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String)
    quantidade = Column(Integer)
    minimo = Column(Integer) # Quantidade mínima para disparar o alerta

# 3. Comando para criar a tabela no arquivo .db
Base.metadata.create_all(bind=engine)
