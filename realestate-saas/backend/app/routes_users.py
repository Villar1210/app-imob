from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.database import get_db
from app.models import User
from app.schemas import UserCreate, UserUpdate, UserResponse, UserListResponse
from app.security import hash_password
from app.dependencies import (
    get_current_tenant_id,
    get_current_user,
    require_admin,
)
import uuid

router = APIRouter(prefix="/api/users", tags=["Users"])


@router.get("", response_model=list[UserListResponse])
async def list_users(
    db: AsyncSession = Depends(get_db),
    tenant_id: uuid.UUID = Depends(get_current_tenant_id),
):
    """
    Lista todos os usuários do tenant autenticado
    
    Filtra automaticamente por tenant_id para garantir isolamento de dados
    """
    result = await db.execute(
        select(User)
        .where(User.tenant_id == tenant_id)
        .order_by(User.created_at.desc())
    )
    users = result.scalars().all()
    return [UserListResponse.model_validate(user) for user in users]


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
    tenant_id: uuid.UUID = Depends(get_current_tenant_id),
):
    """
    Obtém detalhes de um usuário específico
    
    Valida que o usuário pertence ao tenant autenticado
    """
    result = await db.execute(
        select(User).where(
            (User.id == user_id) & (User.tenant_id == tenant_id)
        )
    )
    user = result.scalars().first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuário não encontrado",
        )
    
    return UserResponse.model_validate(user)


@router.post("", response_model=UserResponse)
async def create_user(
    request: UserCreate,
    db: AsyncSession = Depends(get_db),
    tenant_id: uuid.UUID = Depends(get_current_tenant_id),
    _: str = Depends(require_admin),
):
    """
    Cria um novo usuário no tenant
    
    Requer role de Admin
    Valida email único por tenant
    """
    # Verificar se email já existe no tenant
    result = await db.execute(
        select(User).where(
            (User.email == request.email) & (User.tenant_id == tenant_id)
        )
    )
    existing_user = result.scalars().first()
    
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email já cadastrado neste tenant",
        )
    
    # Criar novo usuário
    user = User(
        tenant_id=tenant_id,
        name=request.name,
        email=request.email,
        password_hash=hash_password(request.password),
        role=request.role,
        is_active=True,
    )
    
    db.add(user)
    await db.commit()
    await db.refresh(user)
    
    return UserResponse.model_validate(user)


@router.put("/{user_id}", response_model=UserResponse)
async def update_user(
    user_id: uuid.UUID,
    request: UserUpdate,
    db: AsyncSession = Depends(get_db),
    tenant_id: uuid.UUID = Depends(get_current_tenant_id),
    _: str = Depends(require_admin),
):
    """
    Atualiza um usuário existente
    
    Requer role de Admin
    Valida que o usuário pertence ao tenant autenticado
    """
    result = await db.execute(
        select(User).where(
            (User.id == user_id) & (User.tenant_id == tenant_id)
        )
    )
    user = result.scalars().first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuário não encontrado",
        )
    
    # Atualizar campos
    if request.name is not None:
        user.name = request.name
    if request.email is not None:
        # Verificar se novo email já existe
        result = await db.execute(
            select(User).where(
                (User.email == request.email)
                & (User.tenant_id == tenant_id)
                & (User.id != user_id)
            )
        )
        if result.scalars().first():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email já cadastrado",
            )
        user.email = request.email
    if request.role is not None:
        user.role = request.role
    if request.is_active is not None:
        user.is_active = request.is_active
    
    await db.commit()
    await db.refresh(user)
    
    return UserResponse.model_validate(user)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
    tenant_id: uuid.UUID = Depends(get_current_tenant_id),
    _: str = Depends(require_admin),
):
    """
    Deleta um usuário
    
    Requer role de Admin
    Valida que o usuário pertence ao tenant autenticado
    """
    result = await db.execute(
        select(User).where(
            (User.id == user_id) & (User.tenant_id == tenant_id)
        )
    )
    user = result.scalars().first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuário não encontrado",
        )
    
    await db.delete(user)
    await db.commit()
