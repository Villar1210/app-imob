from sqlmodel import SQLModel, Field, Column, JSON
from sqlalchemy import DateTime, String, Numeric, Text, Boolean, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB
from geoalchemy2 import Geometry
from datetime import datetime
from typing import Optional, Dict, Any
import uuid


class TenantBase(SQLModel):
    """Base para Tenant"""
    name: str = Field(index=True)
    document: str = Field(unique=True, index=True)  # CNPJ
    domain: Optional[str] = None


class Tenant(TenantBase, table=True):
    """Modelo de Tenant (Real Estate Agency)"""
    __tablename__ = "tenants"
    
    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        sa_column=Column(UUID(as_uuid=True), primary_key=True)
    )
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        sa_column=Column(DateTime, default=datetime.utcnow)
    )
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        sa_column=Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    )


class UserBase(SQLModel):
    """Base para User"""
    name: str = Field(index=True)
    email: str = Field(index=True)
    role: str = Field(default="Broker")  # Admin, Manager, Broker
    is_active: bool = Field(default=True)


class User(UserBase, table=True):
    """Modelo de User"""
    __tablename__ = "users"
    
    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        sa_column=Column(UUID(as_uuid=True), primary_key=True)
    )
    tenant_id: uuid.UUID = Field(
        sa_column=Column(UUID(as_uuid=True), ForeignKey("tenants.id"), index=True)
    )
    password_hash: str
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        sa_column=Column(DateTime, default=datetime.utcnow)
    )
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        sa_column=Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    )


class PropertyBase(SQLModel):
    """Base para Property"""
    title: str = Field(index=True)
    description: Optional[str] = None
    type: str = Field(index=True)  # House, Apt, Warehouse, Land
    status: str = Field(index=True)  # Sale, Rent
    price: float = Field(gt=0)
    attributes: Optional[Dict[str, Any]] = Field(default=None, sa_column=Column(JSONB))


class Property(PropertyBase, table=True):
    """Modelo de Property (Imóvel)"""
    __tablename__ = "properties"
    
    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        sa_column=Column(UUID(as_uuid=True), primary_key=True)
    )
    tenant_id: uuid.UUID = Field(
        sa_column=Column(UUID(as_uuid=True), ForeignKey("tenants.id"), index=True)
    )
    geom: Optional[str] = Field(
        default=None,
        sa_column=Column(Geometry("POINT", srid=4326), index=True)
    )
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        sa_column=Column(DateTime, default=datetime.utcnow)
    )
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        sa_column=Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    )
