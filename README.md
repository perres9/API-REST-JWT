# FastAPI Auth Starter

![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-green?logo=fastapi)
![License](https://img.shields.io/badge/License-MIT-yellow)

API REST completa com autenticação JWT, CRUD de usuários e boas práticas de desenvolvimento.

## Features

- **Autenticação JWT** - Login seguro com tokens de acesso e refresh
- **CRUD de Usuários** - Criar, ler, atualizar e deletar usuários
- **Hash de Senhas** - Senhas criptografadas com bcrypt
- **Validação** - Schemas Pydantic para validação de dados
- **Documentação Automática** - Swagger UI e ReDoc integrados
- **SQLAlchemy** - ORM para banco de dados
- **Docker Ready** - Containerização completa
- **Testes** - Testes automatizados com pytest

## Quick Start

### Pré-requisitos

- Python 3.11+
- pip ou poetry

### Instalação

```bash
# Clone o repositório
git clone https://github.com/perres9/fastapi-auth-starter.git
cd fastapi-auth-starter

# Crie um ambiente virtual
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Instale as dependências
pip install -r requirements.txt

# Configure as variáveis de ambiente
copy .env.example .env

# Execute a aplicação
uvicorn app.main:app --reload
```

### Com Docker

```bash
docker-compose up -d
```

## Documentação da API

Após iniciar o servidor, acesse:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Endpoints

### Autenticação

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/api/v1/auth/register` | Registrar novo usuário |
| POST | `/api/v1/auth/login` | Login (retorna JWT) |
| POST | `/api/v1/auth/refresh` | Renovar token |
| GET | `/api/v1/auth/me` | Dados do usuário logado |

### Usuários

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/api/v1/users` | Listar usuários |
| GET | `/api/v1/users/{id}` | Buscar usuário por ID |
| PUT | `/api/v1/users/{id}` | Atualizar usuário |
| DELETE | `/api/v1/users/{id}` | Deletar usuário |

## Estrutura do Projeto

```
fastapi-auth-starter/
├── app/
│   ├── __init__.py
│   ├── main.py              # Aplicação FastAPI
│   ├── config.py            # Configurações
│   ├── database.py          # Conexão com banco
│   ├── models/              # Modelos SQLAlchemy
│   │   ├── __init__.py
│   │   └── user.py
│   ├── schemas/             # Schemas Pydantic
│   │   ├── __init__.py
│   │   ├── user.py
│   │   └── token.py
│   ├── routers/             # Rotas da API
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   └── users.py
│   ├── services/            # Lógica de negócio
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   └── user.py
│   └── utils/               # Utilitários
│       ├── __init__.py
│       └── security.py
├── tests/                   # Testes
│   ├── __init__.py
│   ├── conftest.py
│   └── test_auth.py
├── .env.example
├── .gitignore
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

## Testes

```bash
pytest -v
```

## Variáveis de Ambiente

| Variável | Descrição | Padrão |
|----------|-----------|--------|
| `DATABASE_URL` | URL do banco de dados | `sqlite:///./app.db` |
| `SECRET_KEY` | Chave secreta JWT | - |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Expiração do token | `30` |
| `ALGORITHM` | Algoritmo JWT | `HS256` |

## Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## Autor

**perres9**

- GitHub: [@perres9](https://github.com/perres9)
- LinkedIn: [perres9](https://linkedin.com/in/perres9)
- Instagram: [@perres9](https://instagram.com/perres9)

---

Se este projeto te ajudou, deixe uma estrela!
