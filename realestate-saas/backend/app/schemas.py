from pydantic import BaseModel, EmailStr, Field
from typing import Optional, Dict, Any
from datetime import datetime
import uuid


# ============ TENANT SCHEMAS ============

class TenantCreate(BaseModel):
    """Schema para criar Tenant"""
    name: str = Field(..., min_length=1, max_length=255)
    document: str = Field(..., min_length=14, max_length=20)  # CNPJ
    domain: Optional[str] = None


class TenantUpdate(BaseModel):
    """Schema para atualizar Tenant"""
    name: Optional[str] = None
    domain: Optional[str] = None


class TenantResponse(BaseModel):
    """Schema de resposta para Tenant"""
    id: uuid.UUID
    name: str
    document: str
    domain: Optional[str]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ============ USER SCHEMAS ============

class UserCreate(BaseModel):
    """Schema para criar User"""
    name: str = Field(..., min_length=1, max_length=255)
    email: EmailStr
    password: str = Field(..., min_length=8)
    role: str = Field(default="Broker")


class UserUpdate(BaseModel):
    """Schema para atualizar User"""
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    role: Optional[str] = None
    is_active: Optional[bool] = None


class UserResponse(BaseModel):
    """Schema de resposta para User"""
    id: uuid.UUID
    tenant_id: uuid.UUID
    name: str
    email: str
    role: str
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class UserListResponse(BaseModel):
    """Schema de resposta para lista de Users"""
    id: uuid.UUID
    name: str
    email: str
    role: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


# ============ AUTHENTICATION SCHEMAS ============

class LoginRequest(BaseModel):
    """Schema para requisição de login"""
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    """Schema de resposta de token"""
    access_token: str
    token_type: str = "bearer"
    user: UserResponse


class TokenPayload(BaseModel):
    """Schema do payload do JWT"""
    user_id: uuid.UUID
    tenant_id: uuid.UUID
    email: str
    role: str


# ============ PROPERTY SCHEMAS ============

class PropertyCreate(BaseModel):
    """Schema para criar Property"""
    title: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    type: str = Field(...)  # House, Apt, Warehouse, Land
    status: str = Field(...)  # Sale, Rent
    price: float = Field(..., gt=0)
    attributes: Optional[Dict[str, Any]] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None


class PropertyUpdate(BaseModel):
    """Schema para atualizar Property"""
    title: Optional[str] = None
    description: Optional[str] = None
    type: Optional[str] = None
    status: Optional[str] = None
    price: Optional[float] = None
    attributes: Optional[Dict[str, Any]] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None


class PropertyResponse(BaseModel):
    """Schema de resposta para Property"""
    id: uuid.UUID
    tenant_id: uuid.UUID
    title: str
    description: Optional[str]
    type: str
    status: str
    price: float
    attributes: Optional[Dict[str, Any]]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class PropertyListResponse(BaseModel):
    """Schema de resposta para lista de Properties"""
    id: uuid.UUID
    title: str
    type: str
    status: str
    price: float
    created_at: datetime

    class Config:
        from_attributes = True


# ============ ERROR SCHEMAS ============

class ErrorResponse(BaseModel):
    """Schema de resposta de erro"""
    detail: str
    status_code: int
