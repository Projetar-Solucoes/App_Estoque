from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel 
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

app = FastAPI()

seguranca = HTTPBearer()

produtos = []

usuarios = [ {"nome_usuario": "admin", "senha": "123456"} ]

token = "token-123"

class Produto(BaseModel):
    id: int
    nome: str
    quantidade: int 
    descricao: str 
    preco: float 
    disponivel: bool 

class Usuario(BaseModel):
    nome_usuario: str 
    senha: str



@app.post("/login")
def login(usuario: Usuario):
    for user in usuarios:
        if user["nome_usuario"] == usuario.nome_usuario and user["senha"] == usuario.senha:
            return {"token": token}

def verificar_token(credenciais: HTTPAuthorizationCredentials = Depends(seguranca)):
    if credenciais.credentials != token:
        raise HTTPException(status_code=401)
    return True

@app.post("/produtos")
def adicionar_produto(produto: Produto, autenticado: bool = Depends(verificar_token)):
    produtos.append(produto)
    return produto

@app.get("/produtos")
def listar_produtos(autenticado: bool = Depends(verificar_token)):
    return produtos

@app.put("/produtos/{id}")
def atualizar_produto(id: int, produto: Produto, autenticado: bool = Depends(verificar_token)):
    produtos[id] = produto 
    return produto 

@app.delete("/produtos/{id}")
def deletar_produto(id: int, autenticado: bool = Depends(verificar_token)):
    produtos.pop(id)
    return produtos 


