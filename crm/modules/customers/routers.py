from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

from crm.common.pagination import PaginationParams, PaginationResponse
from crm.core.database import get_db
from crm.core.permissions import admin_manager_permission, admin_manager_user_permission
from crm.modules.customers import crud
from crm.modules.customers.schema import CustomerFilter

from .schema import CustomerCreate, CustomerRead, CustomerUpdate

router = APIRouter(prefix='/customers', tags=["Customers"])


@router.post('', dependencies=[Depends(admin_manager_permission)], response_model=CustomerRead, status_code=status.HTTP_201_CREATED)
async def create_customer(new_customer_data: CustomerCreate, db: AsyncSession = Depends(get_db)):
    try:
        new_customer = await crud.create_customer(db=db, new_customer_data=new_customer_data)
    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="Customer with this email or phone already exists"
        ) from None
    return new_customer


@router.get('', dependencies=[Depends(admin_manager_user_permission)], response_model=PaginationResponse[CustomerRead])
async def get_customers(
    filter: CustomerFilter = Depends(),
    pagination: PaginationParams = Depends(),
    db: AsyncSession = Depends(get_db)
        ):
    customers, total = await crud.get_customers(db=db, pagination=pagination, filters=filter)
    return {
        'items': customers,
        'total': total,
        'limit': pagination.limit,
        'offset': pagination.offset
    }


@router.get('/{customer_id}', response_model=CustomerRead, dependencies=[Depends(admin_manager_user_permission)])
async def get_customer(customer_id: int, db: AsyncSession = Depends(get_db)):
    customer = await crud.get_customer(db=db, customer_id=customer_id)

    if customer:
        return customer
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found"
        )


@router.patch('/{customer_id}', response_model=CustomerRead, dependencies=[Depends(admin_manager_permission)])
async def update_customer(new_customer_data: CustomerUpdate, customer_id: int, db: AsyncSession = Depends(get_db)):
    
    try:
        updated_customer = await crud.update_customer(db=db, new_customer_data=new_customer_data, customer_id=customer_id)

    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="Customer with this email or phone already exists"
        ) from None

    if updated_customer:
        return updated_customer
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found"
        )


@router.delete('/{customer_id}', dependencies=[Depends(admin_manager_permission)], status_code=status.HTTP_204_NO_CONTENT)
async def delete_customer(customer_id: int, db: AsyncSession = Depends(get_db)):
    customer = await crud.get_customer(customer_id=customer_id, db=db)

    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found"
        )
    try:
        await crud.delete_customer(customer=customer, db=db)
    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="Customer has associated deals and cannot be deleted"
        ) from None

