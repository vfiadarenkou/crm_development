from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from crm.core.database import get_db
from crm.core.security import get_current_user
from crm.core.permissions import admin_manager_permission, admin_manager_user_permission
from crm.modules.customers import crud

from .schema import CustomerCreate, CustomerUpdate, CustomerRead

from crm.modules.customers.schema import CustomerFilter
from crm.common.pagination import PaginationParams, PaginationResponse

router = APIRouter(prefix='/customers', tags=["Customers"])


@router.post('/create', dependencies=[Depends(admin_manager_permission)])
async def create_customer(new_customer_data: CustomerCreate, db: AsyncSession = Depends(get_db)):
    new_customer = await crud.create_customer(db=db, new_customer_data=new_customer_data)
    return new_customer


@router.get('', dependencies=[Depends(admin_manager_user_permission)], response_model=PaginationResponse[CustomerRead])
async def get_customers(
    filter: CustomerFilter = Depends(),
    pagination: PaginationParams = Depends(),
    db: AsyncSession = Depends(get_db)
        ):
    customers, total = await crud.get_customers(db=db, pagination=pagination, filters=filter)
    return {
        'customers': customers,
        'total': total,
        'limit': pagination.limit,
        'offset': pagination.offset
    }


@router.get('/{customer_id}', dependencies=[Depends(admin_manager_user_permission)])
async def get_customer(customer_id: int, db: AsyncSession = Depends(get_db)):
    customer = await crud.get_customer(db=db, customer_id=customer_id)

    if customer:
        return customer
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found"
        )


@router.put('/{customer_id}/update', dependencies=[Depends(admin_manager_permission)])
async def update_customer(new_customer_data: CustomerUpdate, customer_id: int, db: AsyncSession = Depends(get_db)):
    updated_customer = await crud.update_customer(db=db, new_customer_data=new_customer_data, customer_id=customer_id)

    if updated_customer:
        return updated_customer
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found"
        )


@router.delete('/{customer_id}/delete', dependencies=[Depends(admin_manager_permission)])
async def delete_customer(customer_id: int, db: AsyncSession = Depends(get_db)):
    customer = await crud.get_customer(customer_id=customer_id, db=db)

    if customer:
        await crud.delete_customer(customer_id=customer_id, db=db)
        return
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found"
        )
