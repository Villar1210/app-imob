from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.database import get_db
from app.models import User, Tenant
from app.schemas import LoginRequest, TokenResponse, UserResponse
from app.security import verify_password, create_access_token, hash_password
from app.dependencies import get_current_user
import uuid

router = APIRouter(prefix="/api/auth", tags=["Authentication"])


@router.post("/login", response_model=TokenResponse)
async def login(
    request: LoginRequest,
    db: AsyncSession = Depends(get_db),
):
    """
    Endpoint de login
    
    Valida email e senha, retorna JWT token se credenciais forem válidas
    """
    # Buscar usuário por email
    result = await db.execute(
        select(User).where(User.email == request.email)
    )
    user = result.scalars().first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou senha inválidos",
        )
    
    # Verificar senha
    if not verify_password(request.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou senha inválidos",
        )
    
    # Verificar se usuário está ativo
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Usuário inativo",
        )
    
    # Gerar token
    access_token = create_access_token(
        user_id=user.id,
        tenant_id=user.tenant_id,
        email=user.email,
        role=user.role,
    )
    
    return TokenResponse(
        access_token=access_token,
        user=UserResponse.model_validate(user),
    )


@router.post("/register", response_model=TokenResponse)
async def register(
    request: LoginRequest,
    db: AsyncSession = Depends(get_db),
):
    """
    Endpoint de registro (apenas para demo)
    
    Cria um novo usuário e tenant de teste
    """
    # Verificar se email já existe
    result = await db.execute(
        select(User).where(User.email == request.email)
    )
    existing_user = result.scalars().first()
    
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email já cadastrado",
        )
    
    # Criar tenant
    tenant = Tenant(
        name="Demo Real Estate Agency",
        document="00.000.000/0000-00",
    )
    db.add(tenant)
    await db.flush()
    
    # Criar usuário
    user = User(
        tenant_id=tenant.id,
        name="Admin User",
        email=request.email,
        password_hash=hash_password(request.password),
        role="Admin",
        is_active=True,
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    
    # Gerar token
    access_token = create_access_token(
        user_id=user.id,
        tenant_id=user.tenant_id,
        email=user.email,
        role=user.role,
    )
    
    return TokenResponse(
        access_token=access_token,
        user=UserResponse.model_validate(user),
    )


@router.get("/me", response_model=UserResponse)
async def get_current_user_info(
    current_user=Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Obtém informações do usuário autenticado"""
    result = await db.execute(
        select(User).where(User.id == current_user.user_id)
    )
    user = result.scalars().first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuário não encontrado",
        )
    
    return UserResponse.model_validate(user)
