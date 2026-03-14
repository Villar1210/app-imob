from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer
from starlette.requests import Request
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.security import decode_token
from app.schemas import TokenPayload
import uuid

security = HTTPBearer()


async def get_current_user(
    request: Request,
) -> TokenPayload:
    """Extrai e valida o token JWT do header Authorization"""
    auth_header = request.headers.get("Authorization")
    
    if not auth_header or not auth_header.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token não fornecido",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    token = auth_header.split(" ")[1]
    payload = decode_token(token)
    
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido ou expirado",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return payload


async def get_current_tenant_id(
    current_user: TokenPayload = Depends(get_current_user),
) -> uuid.UUID:
    """Obtém o tenant_id do usuário autenticado"""
    return current_user.tenant_id


async def get_current_user_id(
    current_user: TokenPayload = Depends(get_current_user),
) -> uuid.UUID:
    """Obtém o user_id do usuário autenticado"""
    return current_user.user_id


async def get_current_user_role(
    current_user: TokenPayload = Depends(get_current_user),
) -> str:
    """Obtém o role do usuário autenticado"""
    return current_user.role


def require_admin(role: str = Depends(get_current_user_role)):
    """Valida se o usuário é Admin"""
    if role != "Admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Apenas administradores podem acessar este recurso",
        )
    return role


def require_manager_or_admin(role: str = Depends(get_current_user_role)):
    """Valida se o usuário é Manager ou Admin"""
    if role not in ["Manager", "Admin"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Acesso negado",
        )
    return role
