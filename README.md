# API de Pedidos

API REST para gerenciamento de pedidos com autenticação de usuários, construída com **FastAPI**, **SQLAlchemy** e **Alembic**.

## Funcionalidades

- Cadastro e login de usuários
- Autenticação com JWT (token de acesso)
- Criação, listagem e consulta de pedidos
- Cancelamento e finalização de pedidos
- Migrações de banco de dados com Alembic
- Documentação interativa automática (Swagger / ReDoc)

> Ajuste a lista acima conforme o que a sua API realmente faz.

## Tecnologias

- [Python 3.10+](https://www.python.org/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [SQLAlchemy](https://www.sqlalchemy.org/)
- [Alembic](https://alembic.sqlalchemy.org/)
- [Pydantic](https://docs.pydantic.dev/)
- SQLite (desenvolvimento)
- JWT para autenticação

## Estrutura do projeto

```
.
├── Alembic/            # Migrações do banco de dados
├── alembic.ini         # Configuração do Alembic
├── main.py             # Ponto de entrada da aplicação
├── models.py           # Modelos do banco (SQLAlchemy)
├── schemas.py          # Schemas de validação (Pydantic)
├── auth_routes.py      # Rotas de autenticação
├── order_routes.py     # Rotas de pedidos
├── dependencies.py     # Dependências (sessão do banco, usuário autenticado)
├── testes.py           # Testes
└── requirements.txt    # Dependências do projeto
```

## Como rodar localmente

### 1. Clone o repositório

```bash
git clone https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git
cd SEU_REPOSITORIO
```

### 2. Crie e ative o ambiente virtual

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
SECRET_KEY=sua_chave_secreta_aqui
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Para gerar uma chave segura:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### 5. Execute as migrações

```bash
alembic upgrade head
```

### 6. Inicie o servidor

```bash
uvicorn main:app --reload
```

A API estará disponível em `http://127.0.0.1:8000`.

## Documentação da API

Com o servidor rodando, acesse:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## Principais endpoints

| Método | Rota                  | Descrição                    | Autenticação |
|--------|-----------------------|------------------------------|--------------|
| POST   | `/auth/criar_conta`   | Cadastra um novo usuário     | Não          |
| POST   | `/auth/login`         | Realiza login e retorna JWT  | Não          |
| POST   | `/pedidos/pedido`     | Cria um novo pedido          | Sim          |
| GET    | `/pedidos/listar`     | Lista os pedidos             | Sim          |

> Substitua pelas rotas reais do seu projeto.

Para acessar rotas protegidas, envie o token no cabeçalho:

```
Authorization: Bearer SEU_TOKEN
```

## Migrações

Criar uma nova migração após alterar os modelos:

```bash
alembic revision --autogenerate -m "descrição da mudança"
alembic upgrade head
```

## Testes

```bash
pytest
```

## Melhorias futuras

- [ ] Migrar de SQLite para PostgreSQL
- [ ] Containerizar com Docker
- [ ] Adicionar mais testes automatizados
- [ ] Deploy em produção

## Autor

Feito por **Willian Macedo**

- GitHub: https://github.com/WillianMacedo-09
- LinkedIn: www.linkedin.com/in/willian-c-macedo
