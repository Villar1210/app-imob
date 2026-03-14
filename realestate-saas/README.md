# Real Estate SaaS Multi-Tenant Ecosystem (B2B2C)

Uma plataforma SaaS robusta e escalável para gerenciamento de imóveis com suporte a múltiplos inquilinos (real estate agencies), construída com tecnologias modernas e melhores práticas de segurança.

## 🏗️ Arquitetura

### Stack Tecnológico

| Camada | Tecnologia | Versão |
|--------|-----------|--------|
| **Backend** | Python + FastAPI | 3.11+ |
| **Frontend** | Next.js + React + Tailwind CSS | 14+ |
| **Database** | PostgreSQL + PostGIS | 16 + 3.4 |
| **Autenticação** | JWT (HS256) | - |
| **ORM** | SQLModel + SQLAlchemy | - |
| **Migrações** | Alembic | - |
| **Containerização** | Docker + Docker Compose | - |

### Princípios de Design

- **Multi-Tenancy**: Isolamento rigoroso de dados por `tenant_id` em todas as entidades críticas
- **Row-Level Security (RLS)**: Filtros de segurança no middleware FastAPI
- **JWT Authentication**: Tokens contêm `tenant_id` para validação de contexto
- **Clean Architecture**: Separação clara entre modelos, repositórios, serviços e rotas
- **SOLID Principles**: Injeção de dependência, responsabilidade única, aberto/fechado

## 📋 Sprint 1 - Deliverables

### 1. Infraestrutura e Setup
- ✅ `docker-compose.yml` com API, Frontend e Database
- ✅ Estrutura de pastas `/backend` e `/frontend`
- ✅ `.gitignore` configurado para Python e Node.js

### 2. Modelagem de Dados
- ✅ **Tenants**: id (UUID), name, document (CNPJ), domain, created_at
- ✅ **Users**: id (UUID), tenant_id (FK), name, email, password_hash, role, is_active
- ✅ **Properties**: id (UUID), tenant_id (FK), title, description, type, status, price, attributes (JSONB), geom (PostGIS Point)

### 3. Backend API (FastAPI)
- ✅ Rota de Login com geração de JWT
- ✅ CRUD de Users protegido (filtrado por tenant)
- ✅ CRUD de Properties com validação JSONB

### 4. Frontend (Next.js)
- ✅ Tela de Login
- ✅ Dashboard protegido com listagem de imóveis

### 5. Versionamento (Git)
- ✅ Repositório inicializado
- ✅ Commit inicial realizado

## 🚀 Como Executar Localmente

### Pré-requisitos

- Docker e Docker Compose instalados
- Git configurado
- Node.js 18+ (para desenvolvimento local do frontend)
- Python 3.11+ (para desenvolvimento local do backend)

### Passos para Executar

#### 1. Clonar o Repositório

```bash
git clone <seu-repositorio-url>
cd realestate-saas
```

#### 2. Iniciar os Serviços com Docker Compose

```bash
docker-compose up -d
```

Este comando irá:
- Criar e iniciar o container PostgreSQL com PostGIS
- Criar e iniciar o container da API FastAPI
- Criar e iniciar o container do Frontend Next.js

#### 3. Aguardar a Inicialização

Aguarde 30-60 segundos para que todos os serviços estejam prontos:

```bash
docker-compose logs -f api
```

Quando ver a mensagem `Uvicorn running on http://0.0.0.0:8000`, a API está pronta.

#### 4. Acessar a Aplicação

- **Frontend**: http://localhost:3000
- **API**: http://localhost:8000
- **Documentação API**: http://localhost:8000/docs

#### 5. Credenciais de Teste

As migrações automáticas criarão um tenant de teste:

```
Tenant: Demo Real Estate Agency
CNPJ: 00.000.000/0000-00

Usuário Admin:
Email: admin@demo.com
Senha: admin123456
```

### Parar os Serviços

```bash
docker-compose down
```

### Remover Volumes (Limpar Banco de Dados)

```bash
docker-compose down -v
```

## 🔧 Desenvolvimento Local (Sem Docker)

### Backend

```bash
cd backend

# Criar ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows

# Instalar dependências
pip install -r requirements.txt

# Executar migrações
alembic upgrade head

# Iniciar servidor
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend

# Instalar dependências
npm install

# Iniciar servidor de desenvolvimento
npm run dev
```

## 📁 Estrutura de Pastas

```
realestate-saas/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                 # Aplicação FastAPI
│   │   ├── config.py               # Configurações
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── tenant.py
│   │   │   ├── user.py
│   │   │   └── property.py
│   │   ├── schemas/
│   │   │   ├── __init__.py
│   │   │   ├── tenant.py
│   │   │   ├── user.py
│   │   │   └── property.py
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── auth.py
│   │   │   ├── users.py
│   │   │   └── properties.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── auth_service.py
│   │   │   ├── user_service.py
│   │   │   └── property_service.py
│   │   ├── core/
│   │   │   ├── __init__.py
│   │   │   ├── security.py         # JWT e autenticação
│   │   │   └── dependencies.py     # Injeção de dependências
│   │   └── database.py
│   ├── alembic/
│   │   ├── versions/
│   │   ├── env.py
│   │   └── script.py.mako
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── frontend/
│   ├── app/
│   │   ├── page.tsx                # Home/Login
│   │   ├── dashboard/
│   │   │   └── page.tsx
│   │   ├── layout.tsx
│   │   └── globals.css
│   ├── components/
│   │   ├── LoginForm.tsx
│   │   ├── PropertyCard.tsx
│   │   └── Navigation.tsx
│   ├── lib/
│   │   ├── api.ts
│   │   └── auth.ts
│   ├── public/
│   ├── package.json
│   ├── tsconfig.json
│   ├── tailwind.config.ts
│   ├── Dockerfile
│   └── .env.example
├── docker-compose.yml
├── .gitignore
└── README.md
```

## 🔐 Segurança Multi-Tenant

### Isolamento de Dados

Todas as operações CRUD validam `tenant_id` através de:

1. **JWT Token**: Contém `tenant_id` do usuário autenticado
2. **Middleware de Segurança**: Valida e injeta contexto de tenant
3. **Queries Filtradas**: Todas as queries adicionam filtro `WHERE tenant_id = current_tenant_id`
4. **Validação em Schemas**: Pydantic valida estrutura de dados

### Fluxo de Autenticação

```
1. Usuário faz login com email/senha
2. API valida credenciais no banco
3. API gera JWT com payload: {user_id, tenant_id, email, role}
4. Frontend armazena JWT no localStorage
5. Frontend envia JWT em Authorization header
6. Middleware valida JWT e injeta tenant_id nas dependências
7. Rotas usam tenant_id para filtrar dados
```

## 🗄️ Modelos de Dados

### Tenants
```sql
CREATE TABLE tenants (
  id UUID PRIMARY KEY,
  name VARCHAR(255) NOT NULL,
  document VARCHAR(20) NOT NULL UNIQUE,
  domain VARCHAR(255),
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);
```

### Users
```sql
CREATE TABLE users (
  id UUID PRIMARY KEY,
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  name VARCHAR(255) NOT NULL,
  email VARCHAR(255) NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  role VARCHAR(50) NOT NULL,
  is_active BOOLEAN DEFAULT TRUE,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW(),
  UNIQUE(tenant_id, email)
);
```

### Properties
```sql
CREATE TABLE properties (
  id UUID PRIMARY KEY,
  tenant_id UUID NOT NULL REFERENCES tenants(id),
  title VARCHAR(255) NOT NULL,
  description TEXT,
  type VARCHAR(50) NOT NULL,
  status VARCHAR(50) NOT NULL,
  price NUMERIC(15, 2) NOT NULL,
  attributes JSONB,
  geom GEOMETRY(Point, 4326),
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_properties_tenant_id ON properties(tenant_id);
CREATE INDEX idx_properties_geom ON properties USING GIST(geom);
```

## 📡 Endpoints da API

### Autenticação

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/api/auth/login` | Fazer login e obter JWT |
| POST | `/api/auth/register` | Registrar novo usuário (admin only) |

### Usuários

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/api/users` | Listar usuários do tenant |
| GET | `/api/users/{id}` | Obter detalhes de usuário |
| POST | `/api/users` | Criar novo usuário |
| PUT | `/api/users/{id}` | Atualizar usuário |
| DELETE | `/api/users/{id}` | Deletar usuário |

### Imóveis

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/api/properties` | Listar imóveis do tenant |
| GET | `/api/properties/{id}` | Obter detalhes do imóvel |
| POST | `/api/properties` | Criar novo imóvel |
| PUT | `/api/properties/{id}` | Atualizar imóvel |
| DELETE | `/api/properties/{id}` | Deletar imóvel |
| GET | `/api/properties/search/nearby` | Buscar imóveis próximos (geolocalização) |

## 🔄 Configurar GitHub Origin

Após clonar o repositório, configure o remote do GitHub:

```bash
# Adicionar remote origin
git remote add origin https://github.com/seu-usuario/realestate-saas.git

# Verificar remote configurado
git remote -v

# Fazer push para main
git branch -M main
git push -u origin main
```

## 📝 Próximas Fases (Sprint 2+)

- [ ] Autenticação OAuth2 (Google, GitHub)
- [ ] Busca avançada com filtros geoespaciais
- [ ] Upload de imagens de imóveis com S3
- [ ] Notificações em tempo real (WebSocket)
- [ ] Painel administrativo de tenants
- [ ] Relatórios e analytics
- [ ] Integração com APIs de terceiros (Vivareal, Imobiliário)
- [ ] Mobile app (React Native)

## 🤝 Contribuindo

1. Crie uma branch para sua feature: `git checkout -b feature/minha-feature`
2. Commit suas mudanças: `git commit -m "feat: descrição da feature"`
3. Push para a branch: `git push origin feature/minha-feature`
4. Abra um Pull Request

## 📄 Licença

Este projeto está licenciado sob a MIT License - veja o arquivo LICENSE para detalhes.

## 📞 Suporte

Para dúvidas ou problemas, abra uma issue no repositório.

---

**Desenvolvido com ❤️ por Autonomous Software House**
