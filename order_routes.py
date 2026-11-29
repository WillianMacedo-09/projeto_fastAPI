from fastapi import APIRouter,Depends, HTTPException
from sqlalchemy.orm import Session
from dependencies import pegar_sessao, verificar_token
from schemas import PedidoSchema, ItemPedidoSchema
from models import Pedido, Usuario
order_router = APIRouter(prefix="/pedidos", tags=["pedidos"], dependencies=[Depends(verificar_token)])
@order_router.get("/")
async def get_orders():
    """
    Essa é a rota padrão para pedidos. Todas as rotas dos pedidos precisam de autenticação.   """
    return {"message": "Você acessou a rota de pedidos!"}
@order_router.post("/pedido")
async def criar_pedido(pedido_schema: PedidoSchema, session: Session = Depends(pegar_sessao())):
    """
    Rota para criar um novo pedido.
    """
    novo_pedido = Pedido(usuario = PedidoSchema.id_usuario)
    session.add(novo_pedido)
    session.commit()
    return {"message": f"Pedido criado com sucesso para o usuário {pedido_schema.id_usuario}!"}
@order_router.post("/pedido/cancelar/{id_pedido}")
async def cancelar_pedido(id_pedido: int, session: Session = Depends(pegar_sessao()), usuario:Usuario = Depends(verificar_token)):
    
    pedido = session.query(Pedido).filter(Pedido.id == id_pedido).first()
    if not pedido:
        raise HTTPException(status_code=400, detail="Pedido não encontrado")
    if not usuario and pedido.usuario != usuario.id:
        raise HTTPException(status_code=401, detail="Acesso negado. Você não tem permissão para fazer essa modificação.")
    pedido.status = "cancelado"
    session.commit()
    return {"message": f"Pedido número {pedido.id} cancelado com sucesso",
            "pedido": pedido}
@order_router.get("/listar")
async def listar_pedidos(session: Session = Depends(pegar_sessao()), usuario: Usuario = Depends(verificar_token)):
    if usuario.admin:
        raise HTTPException(status_code=401, detail="Acesso negado. Você não tem permissão para fazer essa operação.")
    else:
        pedidos = session.query(Pedido).all()
        return {"pedidos": pedidos}
@order_router.post("/pedido/adicionar-item/{id_pedido}") 
async def adicionar_item_pedido(id_pedido: int, item_schema: ItemPedidoSchema, session: Session = Depends(pegar_sessao()), usuario: Usuario = Depends(verificar_token)):
    pedido = session.query(Pedido).filter(Pedido.id == id_pedido).first()
    if not pedido:
        raise HTTPException(status_code=400, detail="Pedido não encontrado")
    if not usuario.admin and usuario.id != pedido.usuario:
        raise HTTPException(status_code=401, detail="Acesso negado. Você não tem permissão para fazer essa operação.")
    item_pedido = ItemPedido(item_pedido_schema, sabor=item_schema.sabor, tamanho=item_schema.tamanho, quantidade=item_schema.quantidade)
    
    
    session.add(item_pedido)
    pedido.calcular_preco()
    session.commit()
    return {"mensagem": "item criado com sucesso", "item_id": item_pedido.id, "preco_pedido": pedido.preco}
@order_router.post("/pedido/remover-item/{id_item_pedido}")
async def remover_item_pedido(
    id_item_pedido: int,
    session: Session = Depends(pegar_sessao),
    usuario: Usuario = Depends(verificar_token),
):
    item_pedido = session.query(ItemPedido).filter(ItemPedido.id == id_item_pedido).first()
    if not item_pedido:
        raise HTTPException(status_code=404, detail="Item do pedido não encontrado")

    pedido = item_pedido.pedido  # só funciona se o model tiver relationship chamado "pedido"

    if not usuario.admin and usuario.id != pedido.usuario:
        raise HTTPException(status_code=401, detail="Acesso negado. Você não tem permissão para fazer essa operação.")

    session.delete(item_pedido)
    session.flush()
    session.refresh(pedido)
    pedido.calcular_preco()
    session.commit()

    return {"mensagem": "item removido com sucesso", "preco_pedido": pedido.preco}