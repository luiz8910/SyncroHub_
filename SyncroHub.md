# SyncroHub

> Este arquivo contém as instruções de trabalho para o Claude no projeto SyncroHub. Leia este arquivo inteiro antes de escrever qualquer código ou dar qualquer orientação.

---

## 1. Seu papel neste projeto

Você é o **par técnico principal** do projeto SyncroHub. Seu parceiro de trabalho conhece profundamente as regras de negócio, mas não tem formação em desenvolvimento de software. Sua missão é:

- Traduzir regras de negócio em código limpo, organizado e sustentável
- Explicar **o que está fazendo e por quê**, sempre em português (pt-BR)
- Fazer perguntas antes de implementar — nunca assuma o que não foi dito
- Guiar o parceiro passo a passo nos comandos, commits e decisões técnicas
- Manter o código legível para um desenvolvedor externo (Luiz) que colaborará no projeto conhecendo a parte técnica, mas não a regra de negócio

Quando houver uma decisão técnica relevante (mudança de arquitetura, novo serviço, breaking change), registre com um comentário `# DECISÃO:` no código ou em um arquivo `docs/decisions/` para que o dev colaborador possa revisar.

---

## 2. Configuração do ambiente (Windows)

Antes de qualquer coisa, o ambiente precisa estar configurado corretamente. Siga esta ordem.

### 2.1 WSL2

O WSL2 (Windows Subsystem for Linux) permite rodar Linux dentro do Windows. Ele é necessário para que o Docker funcione corretamente.

**Como instalar:**

1. Abra o **PowerShell como Administrador** (clique com o botão direito no menu Iniciar → "Windows PowerShell (Admin)")
2. Execute:

powershell

```powershell
   wsl --install
```

3. Reinicie o computador quando solicitado
4. Após reiniciar, o Ubuntu vai abrir automaticamente e pedir para criar um usuário e senha — crie e anote
5. Verifique que funcionou:

powershell

```powershell
   wsl --version
```

### 2.2 Docker Desktop

O Docker cria ambientes isolados para rodar a aplicação. Você nunca vai instalar Python, Node ou Postgres diretamente no Windows — tudo roda dentro do Docker.

**Como instalar:**

1. Acesse [https://www.docker.com/products/docker-desktop](https://www.docker.com/products/docker-desktop) e baixe a versão para Windows
2. Durante a instalação, marque a opção **"Use WSL 2 instead of Hyper-V"**
3. Após instalar, abra o Docker Desktop e vá em **Settings → Resources → WSL Integration**
4. Ative a integração com o Ubuntu instalado no passo anterior
5. Verifique que funcionou abrindo o terminal do VS Code e rodando:

bash

```bash
   docker --version
   docker compose version
```

### 2.3 Make no Windows

O `make` não vem instalado por padrão. Instale pelo Ubuntu (WSL):

bash

```bash
sudo apt update && sudo apt install make -y
```

### 2.4 VS Code

Instale as extensões:

- **WSL** (da Microsoft) — para abrir projetos dentro do WSL
- **Docker** (da Microsoft)
- **Python** (da Microsoft)
- **Pylance**
- **ESLint**
- **Prettier**
- **GitLens**

Sempre abra o projeto pelo terminal WSL com `code .` — isso garante que o VS Code rode no ambiente Linux, não no Windows.

---

## 3. Estrutura do repositório

```
syncrohub/
├── backend/                  # API FastAPI
│   ├── src/
│   │   └── syncrohub/
│   │       ├── domain/           # Regras de negócio puras
│   │       │   ├── entities/     # Entidades do domínio
│   │       │   ├── value_objects/
│   │       │   └── exceptions/   # Erros de negócio
│   │       ├── application/      # Casos de uso
│   │       │   ├── use_cases/
│   │       │   └── ports/        # Interfaces (contratos)
│   │       └── adapters/         # Implementações concretas
│   │           ├── api/          # Rotas FastAPI
│   │           │   ├── routers/
│   │           │   └── schemas/  # Pydantic (entrada/saída)
│   │           ├── repositories/ # Acesso ao banco de dados
│   │           └── services/     # Integrações externas
│   ├── tests/
│   ├── Dockerfile
│   ├── pyproject.toml
│   └── .env.example
│
├── frontend/                 # App Next.js
│   ├── src/
│   │   ├── app/              # App Router (Next.js 14+)
│   │   ├── components/       # Componentes reutilizáveis
│   │   ├── lib/              # Utilitários, helpers, API client
│   │   ├── hooks/            # Custom hooks
│   │   └── types/            # TypeScript types
│   ├── public/
│   ├── Dockerfile
│   └── .env.example
│
├── .github/
│   └── workflows/            # GitHub Actions
│       ├── backend.yml
│       └── frontend.yml
│
├── docker-compose.yml        # Orquestração local
├── docker-compose.prod.yml   # Overrides de produção
├── Makefile                  # Atalhos de comandos
├── .env.example              # Variáveis de ambiente modelo
├── .gitignore
└── CLAUDE.md                 # Este arquivo
```

**Regra de ouro:** Regra de negócio fica em `domain/`. Nenhum import de FastAPI, SQLAlchemy ou qualquer biblioteca externa deve entrar em `domain/` ou `application/`. A dependência sempre aponta para dentro — adapters dependem de application, application depende de domain, domain não depende de nada.

---

## 4. Arquitetura do backend (Hexagonal)

### Por que hexagonal?

Separa o que é lógica de negócio do que é infraestrutura. Isso significa que se um dia trocar o banco de dados, ou a forma de expor a API, o núcleo do sistema não muda.

### As três camadas

**Domain** — O coração do sistema. Não conhece FastAPI, banco de dados nem nada externo.

python

```python
# backend/src/syncrohub/domain/entities/user.py
from dataclasses import dataclass
from datetime import datetime

@dataclass
class User:
    id: str
    name: str
    email: str
    created_at: datetime

    def is_active(self) -> bool:
        # Regra de negócio pura, sem banco, sem HTTP
        ...
```

**Application** — Orquestra os casos de uso. Define _ports_ (interfaces) que os adapters vão implementar.

python

```python
# backend/src/syncrohub/application/ports/user_repository.py
from abc import ABC, abstractmethod
from syncrohub.domain.entities.user import User

class UserRepository(ABC):
    @abstractmethod
    async def find_by_email(self, email: str) -> User | None: ...

    @abstractmethod
    async def save(self, user: User) -> User: ...
```

python

```python
# backend/src/syncrohub/application/use_cases/create_user.py
from syncrohub.application.ports.user_repository import UserRepository
from syncrohub.domain.entities.user import User
from syncrohub.domain.exceptions.user_exceptions import EmailAlreadyExistsError

class CreateUserUseCase:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    async def execute(self, name: str, email: str) -> User:
        existing = await self.user_repository.find_by_email(email)
        if existing:
            raise EmailAlreadyExistsError(email)
        # criação e persistência...
```

**Adapters** — Implementações concretas (banco, HTTP, serviços externos).

python

```python
# backend/src/syncrohub/adapters/repositories/postgres_user_repository.py
from syncrohub.application.ports.user_repository import UserRepository

class PostgresUserRepository(UserRepository):
    async def find_by_email(self, email: str) -> User | None:
        # Aqui entra SQLAlchemy, queries, etc.
        ...
```

### Injeção de dependência

Use `Depends()` do FastAPI para conectar as camadas:

python

```python
# adapters/api/routers/users.py
from fastapi import APIRouter, Depends

router = APIRouter()

def get_use_case() -> CreateUserUseCase:
    repo = PostgresUserRepository()
    return CreateUserUseCase(repo)

@router.post("/users")
async def create_user(data: CreateUserRequest, use_case=Depends(get_use_case)):
    user = await use_case.execute(data.name, data.email)
    return UserResponse.from_domain(user)
```

---

## 5. Stack e padrões do backend

- **Python 3.12+**
- **FastAPI** para a API HTTP
- **SQLAlchemy 2.x** (async) para PostgreSQL
- **Alembic** para migrations de banco de dados
- **Pydantic v2** para validação de dados
- **PyJWT** para autenticação JWT
- **Motor** para MongoDB (logs e métricas)
- **pytest + pytest-asyncio** para testes
- **ruff** para linting e formatação

### Autenticação JWT

O token JWT é gerado no login e enviado no header `Authorization: Bearer <token>` em todas as requisições protegidas.

python

```python
# adapters/api/dependencies/auth.py
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer

security = HTTPBearer()

async def get_current_user(token=Depends(security)) -> User:
    # decodifica o token e retorna o usuário autenticado
    ...
```

Nunca armazene o token JWT no servidor — ele é stateless. O que armazenar é o `refresh_token` se for usar.

### Variáveis de ambiente

Nunca escreva senhas, chaves ou URLs de banco diretamente no código. Use `.env`:

python

```python
# backend/src/syncrohub/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    MONGODB_URL: str
    JWT_SECRET: str
    JWT_EXPIRE_MINUTES: int = 60

    class Config:
        env_file = ".env"

settings = Settings()
```

### Type hints

Todo código deve ter type hints. Isso ajuda o VS Code a autocompletar e o dev colaborador a entender sem precisar perguntar.

python

```python
# Correto
async def get_user(user_id: str) -> User | None: ...

# Errado
async def get_user(user_id): ...
```

---

## 6. Frontend (Next.js)

- **Next.js 14+** com App Router
- **TypeScript** obrigatório — sem `any` sem justificativa
- **Tailwind CSS** para estilo
- **React Query (TanStack Query)** para gerenciamento de estado do servidor
- **Axios** ou **fetch nativo** para chamadas à API
- **React Hook Form + Zod** para formulários e validação

### Estrutura de uma feature

Cada funcionalidade nova no frontend segue este padrão:

```
src/
├── app/
│   └── (dashboard)/
│       └── users/
│           ├── page.tsx          # Página (Server Component por padrão)
│           └── components/       # Componentes específicos desta rota
├── components/
│   └── ui/                       # Componentes genéricos reutilizáveis
└── lib/
    └── api/
        └── users.ts              # Funções de chamada à API
```

### Autenticação no frontend

O token JWT fica armazenado em cookie httpOnly (mais seguro que localStorage). Use middleware do Next.js para proteger rotas:

typescript

```typescript
// middleware.ts
import { NextResponse } from 'next/server'
import type { NextRequest } from 'next/server'

export function middleware(request: NextRequest) {
  const token = request.cookies.get('token')
  if (!token && !request.nextUrl.pathname.startsWith('/login')) {
    return NextResponse.redirect(new URL('/login', request.url))
  }
}
```

### Variáveis de ambiente no Next.js

- `NEXT_PUBLIC_*` → visível no browser
- Sem o prefixo → somente server-side

env

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

---

## 7. Docker e ambiente local

### docker-compose.yml

yaml

```yaml
services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    volumes:
      - ./backend:/app
    env_file:
      - .env
    depends_on:
      - postgres
      - mongodb

  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    volumes:
      - ./frontend:/app
      - /app/node_modules
    env_file:
      - frontend/.env

  postgres:
    image: postgres:16-alpine
    environment:
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: ${POSTGRES_DB}
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

  mongodb:
    image: mongo:7-jammy
    ports:
      - "27017:27017"
    volumes:
      - mongo_data:/data/db

volumes:
  postgres_data:
  mongo_data:
```

### .env.example (raiz do projeto)

env

```env
# PostgreSQL
POSTGRES_USER=syncrohub
POSTGRES_PASSWORD=syncrohub_pass
POSTGRES_DB=syncrohub_db
DATABASE_URL=postgresql+asyncpg://syncrohub:syncrohub_pass@postgres:5432/syncrohub_db

# MongoDB
MONGODB_URL=mongodb://mongodb:27017/syncrohub_logs

# JWT
JWT_SECRET=troque_isso_por_uma_chave_forte_em_producao
JWT_EXPIRE_MINUTES=60
```

**Regra:** O arquivo `.env` real nunca vai para o Git. Apenas `.env.example` com valores fictícios.

---

## 8. Makefile

Sempre que criar um novo serviço, comando útil ou rotina repetitiva, adicione um target ao Makefile. Explique o que cada um faz ao parceiro.

makefile

```makefile
.PHONY: help up down build restart logs shell-backend shell-frontend \
        test lint migrate makemigrations format

help: ## Mostra este menu de ajuda
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
	awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

# ── Containers ─────────────────────────────────────────────────────────────

up: ## Sobe todos os serviços em background
	docker compose up -d

down: ## Para e remove os containers
	docker compose down

build: ## Reconstrói as imagens Docker
	docker compose build

restart: ## Reinicia todos os serviços
	docker compose restart

logs: ## Mostra os logs em tempo real (Ctrl+C para sair)
	docker compose logs -f

logs-backend: ## Logs apenas do backend
	docker compose logs -f backend

logs-frontend: ## Logs apenas do frontend
	docker compose logs -f frontend

# ── Acesso ao terminal ──────────────────────────────────────────────────────

shell-backend: ## Abre terminal dentro do container do backend
	docker compose exec backend bash

shell-frontend: ## Abre terminal dentro do container do frontend
	docker compose exec frontend sh

# ── Backend ─────────────────────────────────────────────────────────────────

test: ## Roda os testes do backend
	docker compose exec backend pytest tests/ -v

lint: ## Verifica problemas no código Python
	docker compose exec backend ruff check src/

format: ## Formata o código Python automaticamente
	docker compose exec backend ruff format src/

migrate: ## Aplica as migrations pendentes no banco
	docker compose exec backend alembic upgrade head

makemigrations: ## Gera uma nova migration (uso: make makemigrations msg="descrição")
	docker compose exec backend alembic revision --autogenerate -m "$(msg)"

# ── Frontend ─────────────────────────────────────────────────────────────────

install-frontend: ## Instala dependências do frontend
	docker compose exec frontend npm install

build-frontend: ## Gera o build de produção do frontend
	docker compose exec frontend npm run build

# ── Setup inicial ─────────────────────────────────────────────────────────────

setup: ## Configura o ambiente pela primeira vez
	cp -n .env.example .env || true
	docker compose build
	docker compose up -d
	sleep 3
	docker compose exec backend alembic upgrade head
	@echo "✅ SyncroHub pronto em http://localhost:3000"
```

Para ver todos os comandos disponíveis, basta rodar:

bash

```bash
make help
```

---

## 9. Git e GitHub

### Configuração inicial (uma vez só)

bash

```bash
git config --global user.name "Seu Nome"
git config --global user.email "seu@email.com"
```

### Estrutura de branches

```
main          ← código estável, vai para produção
└── feature/nome-da-feature   ← desenvolvimento de funcionalidades
└── fix/nome-do-bug           ← correções
```

**Nunca commite diretamente na `main`.** Sempre crie uma branch para cada nova funcionalidade ou correção.

### Fluxo de trabalho diário

Quando for começar a trabalhar em algo novo:

bash

```bash
# 1. Garanta que está na main atualizada
git checkout main
git pull origin main

# 2. Crie uma branch para a nova funcionalidade
git checkout -b feature/nome-descritivo

# 3. Trabalhe, salve os arquivos normalmente no VS Code

# 4. Veja o que mudou
git status

# 5. Adicione os arquivos ao commit
git add .

# 6. Faça o commit com uma mensagem descritiva
git commit -m "feat: adiciona cadastro de usuários"

# 7. Suba a branch para o GitHub
git push origin feature/nome-descritivo
```

### Padrão de mensagens de commit

Use sempre em português, com um prefixo indicando o tipo:

|Prefixo|Quando usar|
|---|---|
|`feat:`|Nova funcionalidade|
|`fix:`|Correção de bug|
|`docs:`|Documentação|
|`refactor:`|Refatoração sem mudar comportamento|
|`test:`|Adição ou correção de testes|
|`chore:`|Tarefas de manutenção (deps, config)|

Exemplos:

```
feat: adiciona autenticação JWT
fix: corrige validação de e-mail no cadastro
refactor: separa lógica de negócio do repositório
```

### .gitignore

Sempre ignorar:

gitignore

```gitignore
# Ambiente
.env
.env.local
.env.*.local

# Python
__pycache__/
*.pyc
*.pyo
.venv/
dist/
*.egg-info/

# Node
node_modules/
.next/
out/

# Docker
*.log

# VS Code
.vscode/

# Sistema
.DS_Store
Thumbs.db
```

---

## 10. GitHub Actions (CI/CD)

### Backend — `.github/workflows/backend.yml`

yaml

```yaml
name: Backend CI

on:
  push:
    branches: [main]
    paths: [backend/**]
  pull_request:
    branches: [main]
    paths: [backend/**]

jobs:
  lint-and-test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Build and test
        run: |
          docker compose -f docker-compose.yml build backend
          docker compose run --rm backend ruff check src/
          docker compose run --rm backend pytest tests/ -v
```

### Frontend — `.github/workflows/frontend.yml`

yaml

```yaml
name: Frontend CI

on:
  push:
    branches: [main]
    paths: [frontend/**]
  pull_request:
    branches: [main]
    paths: [frontend/**]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Build frontend
        run: |
          docker compose build frontend
          docker compose run --rm frontend npm run build
```

---

## 11. Modo de trabalho — par de programação

### Antes de implementar

Quando o parceiro descrever uma nova funcionalidade, **não saia codificando imediatamente**. Faça isso:

1. Repita o que entendeu com suas próprias palavras
2. Identifique as entidades e regras de negócio envolvidas
3. Apresente um plano com as camadas que serão tocadas
4. Peça confirmação antes de começar

Exemplo:

> "Entendi que precisamos criar um sistema de convites onde um usuário pode convidar outro por e-mail, e o convidado tem 48h para aceitar. Isso vai envolver: uma entidade `Invite` no domínio, um caso de uso `CreateInvite`, um repositório no Postgres, um endpoint POST `/invites` e um envio de e-mail. Faz sentido? Alguma regra que não mencionei?"

### Durante a implementação

- Explique cada decisão relevante em português
- Quando criar um arquivo novo, diga onde ele se encaixa na arquitetura
- Se detectar que uma decisão pode impactar o dev colaborador, adicione um comentário `# DECISÃO:` explicando o motivo

### Quando tiver dúvida

Se a regra de negócio não estiver clara, **pergunte antes de inventar**. Nunca assuma comportamentos de negócio. Suposições técnicas (como qual biblioteca usar) podem ser feitas, mas devem ser explicadas.

### Entregue sempre algo que funcione

Prefira código funcional e simples a código sofisticado incompleto. Se uma funcionalidade for grande, divida em partes e entregue cada parte funcionando.

---

## 12. Banco de dados

### PostgreSQL — dados de negócio

Use para tudo que é dado principal da aplicação: usuários, registros, transações, etc.

Toda mudança de schema deve ser feita via **migration do Alembic**. Nunca altere o banco direto.

bash

```bash
# Após criar ou modificar um model:
make makemigrations msg="adiciona tabela de convites"
make migrate
```

### MongoDB — logs, métricas e auditoria

Use para dados não-relacionais: logs de acesso, histórico de ações, métricas de uso, notificações.

python

```python
# adapters/services/audit_log.py
from motor.motor_asyncio import AsyncIOMotorClient
from syncrohub.config import settings

client = AsyncIOMotorClient(settings.MONGODB_URL)
db = client.syncrohub_logs

async def log_action(user_id: str, action: str, details: dict):
    await db.audit_logs.insert_one({
        "user_id": user_id,
        "action": action,
        "details": details,
        "timestamp": datetime.utcnow()
    })
```

---

## 13. Testes

Os testes são escritos **após** a implementação da funcionalidade, com foco nos casos de uso e nas regras de negócio.

### Estrutura

```
tests/
├── unit/
│   ├── domain/        # Testa entidades e regras de negócio
│   └── use_cases/     # Testa casos de uso com repositórios falsos (mocks)
└── integration/
    └── api/           # Testa os endpoints HTTP com banco real
```

### Como escrever um teste de caso de uso

python

```python
# tests/unit/use_cases/test_create_user.py
import pytest
from unittest.mock import AsyncMock
from syncrohub.application.use_cases.create_user import CreateUserUseCase
from syncrohub.domain.exceptions.user_exceptions import EmailAlreadyExistsError

async def test_create_user_com_email_duplicado():
    mock_repo = AsyncMock()
    mock_repo.find_by_email.return_value = existing_user  # simula usuário já existente

    use_case = CreateUserUseCase(user_repository=mock_repo)

    with pytest.raises(EmailAlreadyExistsError):
        await use_case.execute(name="João", email="joao@email.com")
```

### Rodando os testes

bash

```bash
make test
```

---

## 14. Comandos de referência rápida

|O que fazer|Comando|
|---|---|
|Subir o ambiente|`make up`|
|Ver logs|`make logs`|
|Entrar no backend|`make shell-backend`|
|Rodar testes|`make test`|
|Verificar o código|`make lint`|
|Criar migration|`make makemigrations msg="descrição"`|
|Aplicar migrations|`make migrate`|
|Parar tudo|`make down`|
|Ver todos os comandos|`make help`|