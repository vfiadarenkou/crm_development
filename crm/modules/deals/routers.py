from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

from crm.common.pagination import PaginationParams, PaginationResponse
from crm.core.database import get_db
from crm.core.permissions import admin_manager_permission, admin_manager_user_permission
from crm.modules.deals import crud

from .schema import DealCreate, DealFilter, DealRead, DealUpdate

router = APIRouter(prefix='/deals', tags=["Deals"])


@router.post('', dependencies=[Depends(admin_manager_permission)], response_model=DealRead, status_code=status.HTTP_201_CREATED)
async def create_deal(new_deal_data: DealCreate, db: AsyncSession = Depends(get_db)):
    try:
        new_deal = await crud.create_deal(new_deal_data=new_deal_data, db=db)
    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Referenced customer or responsible user does not exist",
        ) from None
    return new_deal


@router.get('/{deal_id}', dependencies=[Depends(admin_manager_user_permission)], response_model=DealRead)
async def get_deal(deal_id: int, db: AsyncSession = Depends(get_db)):
    deal = await crud.get_deal(db=db, deal_id=deal_id)

    if deal:
        return deal
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail='Deal not found'
        )


@router.get('', dependencies=[Depends(admin_manager_user_permission)], response_model=PaginationResponse[DealRead])
async def get_deals(
    db: AsyncSession = Depends(get_db),
    filter: DealFilter = Depends(),
    pagination: PaginationParams = Depends()
    ):

    deals, total = await crud.get_deals(db=db, pagination=pagination, filters=filter)

    return {
        'items': deals,
        'total': total,
        'limit': pagination.limit,
        'offset': pagination.offset
    }


@router.patch('/{deal_id}', dependencies=[Depends(admin_manager_permission)], response_model=DealRead)
async def update_deal(new_deal_data: DealUpdate, deal_id: int, db: AsyncSession = Depends(get_db)):
    try:
        new_deal = await crud.update_deal(new_deal_data=new_deal_data, db=db, deal_id=deal_id)
    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Referenced customer or responsible user does not exist",
        ) from None

    if new_deal:
        return new_deal
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail='Deal not found'
        )


@router.delete('/{deal_id}', dependencies=[Depends(admin_manager_permission)], status_code=status.HTTP_204_NO_CONTENT)
async def delete_deal(deal_id: int, db: AsyncSession = Depends(get_db)):
    deal = await crud.get_deal(deal_id=deal_id, db=db)

    if not deal:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Deal not found")
    await crud.delete_deal(deal=deal, db=db)
