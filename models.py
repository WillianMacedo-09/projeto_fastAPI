from sqlalchemy import create_engine, Column, Integer, String, Boolean, Float, ForeignKey
from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy_utils.types import ChoiceType

db = create_engine("sqlite:///banco.db", connect_args={"check_same_thread": False})
Base = declarative_base()


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    nome = Column("nome", String)
    email = Column("email", String, nullable=False)
    senha = Column("senha", String)
    ativo = Column("ativo", Boolean)
    admin = Column("admin", Boolean, default=False)

    def __init__(self, nome, email, senha, ativo=True, admin=False):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.ativo = ativo
        self.admin = admin


class Pedido(Base):
    __tablename__ = "pedidos"

    # STATUS_PEDIDOS = (
    #     ("pendente", "Pendente"),
    #     ("em_andamento", "Em andamento"),
    #     ("concluido", "Concluído"),
    #     ("cancelado", "Cancelado") )

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    usuario = Column("usuario", Integer, ForeignKey("usuarios.id"))
    status = Column("status", String)
    preco = Column("preco", Float)
    itens = relationship("ItemPedido", cascade="all, delete", backref="pedido")

    def __init__(self, usuario, status, preco):
        self.usuario = usuario
        self.status = status
        self.preco = preco
def calcular_preco(self):
    
    
    self.preco = sum(item.preco_unitario * item.quantidade for item in self.itens)

class ItemPedido(Base):
    __tablename__ = "itens_pedido"

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    pedido = Column("pedido", Integer, ForeignKey("pedidos.id"))
    sabor = Column("sabor", String)
    tamanho = Column("tamanho", String)
    quantidade = Column("quantidade", Integer)
    preco_unitario = Column("preco_unitario", Float)

    def __init__(self, pedido, sabor, tamanho, quantidade, preco_unitario):
        self.pedido = pedido
        self.sabor = sabor
        self.tamanho = tamanho
        self.quantidade = quantidade
        self.preco_unitario = preco_unitario