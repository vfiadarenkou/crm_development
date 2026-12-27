import operator

from sqlalchemy import Select, func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

from crm.common.pagination import PaginationParams
from crm.modules.deals.models import DealModel
from crm.modules.deals.schema import DealCreate, DealFilter, DealUpdate


async def create_deal(new_deal_data: DealCreate, db: AsyncSession) -> DealModel:
    new_deal = DealModel(**new_deal_data.model_dump())
    db.add(new_deal)
    
    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise

    await db.refresh(new_deal)
    return new_deal


async def get_deal(deal_id: int, db: AsyncSession) -> DealModel | None:
    deal = await db.execute(select(DealModel).filter(DealModel.id == deal_id))
    return deal.scalars().first()


async def get_deals(
    db: AsyncSession,
    pagination: PaginationParams,
    filters: DealFilter
        ) -> tuple[list[DealModel], int]:

    query = _apply_deal_filters(select(DealModel), filters)

    count_query = select(func.count()).select_from(query.subquery())
    total = await db.scalar(count_query) or 0

    query = query.order_by(DealModel.id).offset(pagination.offset).limit(pagination.limit)
    result = await db.execute(query)
    deals = result.scalars().all()

    return deals, total



async def update_deal(new_deal_data: DealUpdate, deal_id: int, db: AsyncSession) -> DealModel | None:
    deal = await db.execute(select(DealModel).filter(DealModel.id == deal_id))
    db_deal = deal.scalars().first()

    if not db_deal:
        return None
    else:
        params = new_deal_data.model_dump(exclude_unset=True)
        for field, value in params.items():
            setattr(db_deal, field, value)

    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise

    await db.refresh(db_deal)

    return db_deal


async def delete_deal(deal: DealModel, db: AsyncSession) -> None:
    await db.delete(deal)
    await db.commit()


def _apply_deal_filters(query: Select, filters: DealFilter) -> Select:

    str_conditions = {
        DealModel.name: filters.name,
        DealModel.description: filters.description,
    }

    for field, value in str_conditions.items():
        if value is not None:
            query = query.where(field.ilike(f"%{value}%"))

    enum_int_conditions = {
        DealModel.customer_id: filters.customer_id,
        DealModel.responsible_id: filters.responsible_id,
        DealModel.stage: filters.stage,
    }

    for field, value in enum_int_conditions.items():
        if value is not None:
            query = query.where(field == value)

    range_conditions = [
        (DealModel.price, operator.ge, filters.min_price),
        (DealModel.price, operator.le, filters.max_price),
    ]

    for field, op, value in range_conditions:
        if value is not None:
            query = query.where(op(field, value))

    return query
