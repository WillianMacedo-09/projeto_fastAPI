from fastapi import Depends
from sqlalchemy.orm import sessionmaker
from models import db, Usuario, Session
from jose import jwt, JWTError
from main import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES, oauth2_schema
def pegar_sessao():
    try:
        Session = sessionmaker(bind=db)
        yield session
        session = Session()
        session.close()
    finally:
        session.close() 
def verificar_token(token: str = Depends(oauth2_schema), session: Session = Depends(pegar_sessao())):
    """
    Função para verificar a validade do token.
    
    """
    try:
        dic_info = jwt.decode(token, SECRET_KEY, ALGORITHM)
        id_usuario = int(dic_info.get("sub"))
        
    except JWTError:
        
        raise HTTPException(status_code=401, detail="Acesso Negado, verifique a validade do token")
    usuario = session.query(Usuario).filter(Usuario.id == id_usuario).first()
    if not usuario:
        raise HTTPException(status_code=401, detail="Acesso Negado")
    return usuario