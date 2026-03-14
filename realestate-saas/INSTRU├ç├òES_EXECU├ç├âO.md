# Instruções de Execução - Real Estate SaaS Multi-Tenant

## 📋 Pré-requisitos

- **PostgreSQL 14+** com extensão **PostGIS 3.2+**
- **Python 3.11+**
- **Node.js 18+**
- **npm** ou **yarn**

## 🚀 Como Executar Localmente

### 1. Clonar o Repositório

```bash
git clone <seu-repositorio-url>
cd realestate-saas
```

### 2. Configurar o Backend

#### 2.1 Criar ambiente virtual Python

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

#### 2.2 Instalar dependências

```bash
pip install -r requirements.txt
```

#### 2.3 Configurar variáveis de ambiente

```bash
cp .env.example .env
# Editar .env conforme necessário
```

#### 2.4 Aplicar migrações do banco de dados

```bash
alembic upgrade head
```

#### 2.5 Iniciar o servidor FastAPI

```bash
uvicorn app.main:app --reload
```

O servidor estará disponível em `http://localhost:8000`

### 3. Configurar o Frontend

#### 3.1 Instalar dependências

```bash
cd ../frontend
npm install
```

#### 3.2 Configurar variáveis de ambiente

```bash
cp .env.example .env.local
# Editar .env.local conforme necessário
```

#### 3.3 Iniciar o servidor Next.js

```bash
npm run dev
```

O frontend estará disponível em `http://localhost:3000`

## 📝 Credenciais de Teste

Para testar a aplicação, você pode usar as seguintes credenciais:

### Criar um novo usuário (Registro)

1. Acesse `http://localhost:3000`
2. Clique em "Registre-se"
3. Preencha o formulário com:
   - Email: `seu-email@example.com`
   - Senha: `sua-senha-segura`

Isso criará automaticamente um novo tenant e um usuário admin.

### Fazer Login

1. Use o email e senha que você registrou
2. Você será redirecionado para o dashboard

## 🔗 Endpoints da API

### Documentação Interativa

Acesse `http://localhost:8000/docs` para ver a documentação interativa da API (Swagger UI).

### Principais Endpoints

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/api/auth/login` | Fazer login |
| POST | `/api/auth/register` | Registrar novo usuário |
| GET | `/api/auth/me` | Obter usuário autenticado |
| GET | `/api/users` | Listar usuários |
| POST | `/api/users` | Criar usuário (Admin only) |
| GET | `/api/properties` | Listar propriedades |
| POST | `/api/properties` | Criar propriedade |
| PUT | `/api/properties/{id}` | Atualizar propriedade |
| DELETE | `/api/properties/{id}` | Deletar propriedade |

## 🔐 Segurança Multi-Tenant

### Isolamento de Dados

- Todos os dados são filtrados por `tenant_id`
- O JWT token contém `tenant_id` do usuário
- Middleware valida e injeta contexto de tenant
- Queries são filtradas automaticamente

### Autenticação

- JWT com HS256
- Token expira em 24 horas (configurável)
- Senha com hash bcrypt

## 📦 Estrutura do Projeto

```
realestate-saas/
├── backend/
│   ├── app/
│   │   ├── models.py          # Modelos SQLModel
│   │   ├── schemas.py         # Schemas Pydantic
│   │   ├── routes_*.py        # Rotas da API
│   │   ├── security.py        # JWT e hash
│   │   └── dependencies.py    # Injeção de dependências
│   ├── alembic/               # Migrações de banco de dados
│   ├── requirements.txt       # Dependências Python
│   └── Dockerfile
├── frontend/
│   ├── app/                   # Páginas Next.js
│   ├── components/            # Componentes React
│   ├── lib/                   # Utilitários
│   ├── package.json
│   └── Dockerfile
├── docker-compose.yml
└── README.md
```

## 🐛 Troubleshooting

### Erro: "Connection refused" ao conectar no PostgreSQL

- Verifique se o PostgreSQL está em execução
- Confirme as credenciais em `.env`
- Verifique se o banco de dados foi criado

### Erro: "ModuleNotFoundError" no backend

- Certifique-se de que o ambiente virtual está ativado
- Reinstale as dependências: `pip install -r requirements.txt`

### Erro: "Cannot find module" no frontend

- Limpe o cache: `rm -rf node_modules .next`
- Reinstale as dependências: `npm install`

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

## 📚 Próximas Fases

- [ ] Autenticação OAuth2 (Google, GitHub)
- [ ] Busca avançada com filtros geoespaciais
- [ ] Upload de imagens de imóveis
- [ ] Notificações em tempo real (WebSocket)
- [ ] Painel administrativo de tenants
- [ ] Relatórios e analytics
- [ ] Integração com APIs de terceiros
- [ ] Mobile app (React Native)

## 📞 Suporte

Para dúvidas ou problemas, abra uma issue no repositório.

---

**Desenvolvido com ❤️ por Autonomous Software House**
