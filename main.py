from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, Produto

app = FastAPI()

# Função para conectar no banco e fechar depois de usar
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Rota 1: Cadastrar um produto
@app.post("/produtos")
def criar_produto(nome: str, quantidade: int, minimo: int, db: Session = Depends(get_db)):
    novo_produto = Produto(nome=nome, quantidade=quantidade, minimo=minimo)
    db.add(novo_produto)
    db.commit()
    db.refresh(novo_produto)
    return {"mensagem": "Produto cadastrado!", "produto": novo_produto}

# Rota 2: Listar todos os produtos (para você ver se funcionou)
@app.get("/produtos")
def listar_produtos(db: Session = Depends(get_db)):
    return db.query(Produto).all()
