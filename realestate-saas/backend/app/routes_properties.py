from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import and_
from app.database import get_db
from app.models import Property
from app.schemas import (
    PropertyCreate,
    PropertyUpdate,
    PropertyResponse,
    PropertyListResponse,
)
from app.dependencies import (
    get_current_tenant_id,
    get_current_user,
    require_manager_or_admin,
)
import uuid

router = APIRouter(prefix="/api/properties", tags=["Properties"])


@router.get("", response_model=list[PropertyListResponse])
async def list_properties(
    db: AsyncSession = Depends(get_db),
    tenant_id: uuid.UUID = Depends(get_current_tenant_id),
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
):
    """
    Lista todas as propriedades do tenant autenticado
    
    Filtra automaticamente por tenant_id para garantir isolamento de dados
    Suporta paginação com skip e limit
    """
    result = await db.execute(
        select(Property)
        .where(Property.tenant_id == tenant_id)
        .order_by(Property.created_at.desc())
        .offset(skip)
        .limit(limit)
    )
    properties = result.scalars().all()
    return [PropertyListResponse.model_validate(prop) for prop in properties]


@router.get("/{property_id}", response_model=PropertyResponse)
async def get_property(
    property_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
    tenant_id: uuid.UUID = Depends(get_current_tenant_id),
):
    """
    Obtém detalhes de uma propriedade específica
    
    Valida que a propriedade pertence ao tenant autenticado
    """
    result = await db.execute(
        select(Property).where(
            and_(Property.id == property_id, Property.tenant_id == tenant_id)
        )
    )
    property_obj = result.scalars().first()
    
    if not property_obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Propriedade não encontrada",
        )
    
    return PropertyResponse.model_validate(property_obj)


@router.post("", response_model=PropertyResponse)
async def create_property(
    request: PropertyCreate,
    db: AsyncSession = Depends(get_db),
    tenant_id: uuid.UUID = Depends(get_current_tenant_id),
    _: str = Depends(require_manager_or_admin),
):
    """
    Cria uma nova propriedade no tenant
    
    Requer role de Manager ou Admin
    Valida atributos JSONB via Pydantic
    Suporta geolocalização (latitude/longitude)
    """
    # Construir WKT POINT se coordenadas forem fornecidas
    geom = None
    if request.latitude is not None and request.longitude is not None:
        geom = f"SRID=4326;POINT({request.longitude} {request.latitude})"
    
    # Criar propriedade
    property_obj = Property(
        tenant_id=tenant_id,
        title=request.title,
        description=request.description,
        type=request.type,
        status=request.status,
        price=request.price,
        attributes=request.attributes,
        geom=geom,
    )
    
    db.add(property_obj)
    await db.commit()
    await db.refresh(property_obj)
    
    return PropertyResponse.model_validate(property_obj)


@router.put("/{property_id}", response_model=PropertyResponse)
async def update_property(
    property_id: uuid.UUID,
    request: PropertyUpdate,
    db: AsyncSession = Depends(get_db),
    tenant_id: uuid.UUID = Depends(get_current_tenant_id),
    _: str = Depends(require_manager_or_admin),
):
    """
    Atualiza uma propriedade existente
    
    Requer role de Manager ou Admin
    Valida que a propriedade pertence ao tenant autenticado
    """
    result = await db.execute(
        select(Property).where(
            and_(Property.id == property_id, Property.tenant_id == tenant_id)
        )
    )
    property_obj = result.scalars().first()
    
    if not property_obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Propriedade não encontrada",
        )
    
    # Atualizar campos
    if request.title is not None:
        property_obj.title = request.title
    if request.description is not None:
        property_obj.description = request.description
    if request.type is not None:
        property_obj.type = request.type
    if request.status is not None:
        property_obj.status = request.status
    if request.price is not None:
        property_obj.price = request.price
    if request.attributes is not None:
        property_obj.attributes = request.attributes
    
    # Atualizar geolocalização
    if request.latitude is not None and request.longitude is not None:
        property_obj.geom = f"SRID=4326;POINT({request.longitude} {request.latitude})"
    
    await db.commit()
    await db.refresh(property_obj)
    
    return PropertyResponse.model_validate(property_obj)


@router.delete("/{property_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_property(
    property_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
    tenant_id: uuid.UUID = Depends(get_current_tenant_id),
    _: str = Depends(require_manager_or_admin),
):
    """
    Deleta uma propriedade
    
    Requer role de Manager ou Admin
    Valida que a propriedade pertence ao tenant autenticado
    """
    result = await db.execute(
        select(Property).where(
            and_(Property.id == property_id, Property.tenant_id == tenant_id)
        )
    )
    property_obj = result.scalars().first()
    
    if not property_obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Propriedade não encontrada",
        )
    
    await db.delete(property_obj)
    await db.commit()


@router.get("/search/by-type", response_model=list[PropertyListResponse])
async def search_properties_by_type(
    type: str = Query(..., description="Tipo de propriedade"),
    db: AsyncSession = Depends(get_db),
    tenant_id: uuid.UUID = Depends(get_current_tenant_id),
):
    """
    Busca propriedades por tipo
    
    Tipos válidos: House, Apt, Warehouse, Land
    """
    result = await db.execute(
        select(Property).where(
            and_(Property.tenant_id == tenant_id, Property.type == type)
        )
    )
    properties = result.scalars().all()
    return [PropertyListResponse.model_validate(prop) for prop in properties]


@router.get("/search/by-status", response_model=list[PropertyListResponse])
async def search_properties_by_status(
    status: str = Query(..., description="Status da propriedade"),
    db: AsyncSession = Depends(get_db),
    tenant_id: uuid.UUID = Depends(get_current_tenant_id),
):
    """
    Busca propriedades por status
    
    Status válidos: Sale, Rent
    """
    result = await db.execute(
        select(Property).where(
            and_(Property.tenant_id == tenant_id, Property.status == status)
        )
    )
    properties = result.scalars().all()
    return [PropertyListResponse.model_validate(prop) for prop in properties]
