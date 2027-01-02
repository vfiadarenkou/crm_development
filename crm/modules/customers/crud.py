from sqlite3 import IntegrityError

from sqlalchemy import Select, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from crm.common.pagination import PaginationParams

from .models import CustomerModel
from .schema import CustomerCreate, CustomerFilter, CustomerUpdate


async def create_customer(db: AsyncSession, new_customer_data: CustomerCreate) -> CustomerModel | None:
    db_new_customer = CustomerModel(**new_customer_data.model_dump())
    db.add(db_new_customer)
    
    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise

    await db.refresh(db_new_customer)
    return db_new_customer


async def get_customer(db: AsyncSession, customer_id: int) -> CustomerModel | None:
    customer = await db.execute(select(CustomerModel).filter(CustomerModel.id == customer_id))
    return customer.scalars().first()


async def get_customers(
        db: AsyncSession,
        pagination: PaginationParams,
        filters: CustomerFilter
        ) -> tuple[list[CustomerModel], int]:

    query = _apply_filters(select(CustomerModel), filters)

    count_query = select(func.count()).select_from(query.subquery())
    total = await db.scalar(count_query) or 0

    query = query.order_by(CustomerModel.id).offset(pagination.offset).limit(pagination.limit)
    result = await db.execute(query)
    customers = result.scalars().all()

    return customers, total


async def update_customer(db: AsyncSession, customer_id: int, new_customer_data: CustomerUpdate) -> CustomerModel | None:
    customer = await db.execute(select(CustomerModel).filter(CustomerModel.id == customer_id))
    db_customer = customer.scalars().first()

    if not db_customer:
        return None

    updated_customer = new_customer_data.model_dump(exclude_unset=True)

    for field, data in updated_customer.items():
        setattr(db_customer, field, data)

    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise
    
    await db.refresh(db_customer)

    return db_customer


async def delete_customer(db: AsyncSession, customer_id: int) -> None:
    customer = await db.execute(select(CustomerModel).filter(CustomerModel.id == customer_id))
    await db.delete(customer.scalars().first())
    await db.commit()


def _apply_filters(query: Select, filter :CustomerFilter) -> Select:

    conditions = {
        CustomerModel.name: filter.name,
        CustomerModel.phone: filter.phone,
        CustomerModel.email: filter.email,
        CustomerModel.website: filter.website,
        CustomerModel.address: filter.address,
    }

    for field, value in conditions.items():
        if value is not None:
            query = query.where(field.ilike(f"%{value}%"))
    return query
