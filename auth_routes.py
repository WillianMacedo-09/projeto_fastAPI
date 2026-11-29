from fastapi import FastAPI, Depends, HTTPException
from models import Usuario,db
from dependencies import pegar_sessao, verificar_token
from main import bcrypt_context, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES, SECRET_KEY
from schemas import UsuarioSchema, LoginSchema
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone
from fastapi import APIRouter
from fastapi.security import OAuth2PasswordRequestForm
auth_router = APIRouter(prefix="/auth", tags=["auth"])
@auth_router.get("/")
def criar_token(id_usuario, duracao_token=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)):
    data_expiracao = datetime.now(timezone.utc) + duracao_token
    dic_inf= {"sub": str(id_usuario), "exp": data_expiracao}
    jwt_codificado = jwt.encode(dic_inf, SECRET_KEY, ALGORITHM)
    #id_usuario
    #data_expiracao
    #token
    return jwt_codificado

def autenticar_usuario(email: str, senha: str, session):
    """
    Função para autenticar o usuário.
    """
    usuario = session.query(Usuario).filter(Usuario.email == email).first()
    if not usuario:
       return False
    elif not bcrypt_context.verify(senha, usuario.senha):
        return False
    return usuario
async def home():
    """
    Rota para autenticação.
    """
    return {"message": "Você acessou a rota padrão de autenticação!", autenticado: False}
@auth_router.post("/criar_conta")
async def criar_conta(usuario_schema: UsuarioSchema, session: Session= Depends(pegar_sessao())):
    """
    Rota para criar uma nova conta de usuário.
    """
    Session = sessionmaker(bind=db)
    session = Session()
    usuario = session.query(Usuario).filter(Usuario.email == usuario_schema.email).first()
    if usuario:
        raise HTTPException(status_code=400, detail="Email já cadastrado!")
    else:
        senha_criptografada = bcrypt_context.hash(usuario_schema.senha)
        novo_usuario = Usuario(usuario_schema.nome, usuario_schema.email, senha_criptografada, usuario_schema.ativo, usuario_schema.admin)
        session.add(novo_usuario)
        session.commit()
        return {"message": f"usuário cadastrado com sucesso {usuario_schema.email}"}
@auth_router.post("/login-form")
async def login(dados_formulario: OAuth2PasswordRequestForm =Depends(), session: Session = Depends(pegar_sessao())):
    usuario = autenticar_usuario(dados_formulario.username, dados_formulario.password, session)
    """
    Rota para login de usuário.
    """
   
    usuario = session.query(Usuario).filter(Usuario.email == login_schema.email).first()
    if not usuario:
        raise HTTPException(status_code=400, detail="Email não cadastrado!")
    else:
        senha_valida = bcrypt_context.verify(login_schema.senha, usuario.senha)
        if not senha_valida:
            raise HTTPException(status_code=400, detail="Usuário não encontrado ou credenciais inválidas!")
        else:
            access_token = criar_token(usuario.id)
          
            return{"access_token": access_token, 
                   "refresh_token": refresh_token,
                    "token_type": "Bearer"
                    }
@auth_router.get("/refresh_token")
async def use_refresh(usuario: Usuario = Depends(verificar_token)):
    """
    Rota para renovar o token de acesso.
    """
   
    access_token = criar_token(usuario.id)
    return{"access_token": access_token, 
                        "token_type": "Bearer"
                        }