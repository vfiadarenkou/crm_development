import operator
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from crm.common.enums import DealStage

from crm.modules.deals.models import DealModel

class DealBase(BaseModel):
    name: str
    customer_id: int
    responsible_id: int
    price: int = Field(default=None, ge=0)
    stage: DealStage
    description: str | None = None


class DealCreate(DealBase):
    pass


class DealRead(DealBase):
    id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class DealUpdate(BaseModel):
    name: str | None = None
    customer_id: int | None = None
    responsible_id: int | None = None
    price: int | None = Field(default=None, ge=0)
    stage: DealStage | None = None
    description: str | None = None


class DealFilter(BaseModel):
    name: str | None = None
    customer_id: int | None = None
    responsible_id: int | None = None
    stage: DealStage | None = None
    description: str | None = None
    min_price: int | None = None
    max_price: int | None = None


    # def apply_filters(self, query):
    #     str_conditions = {
    #         DealModel.name: self.name,
    #         DealModel.description: self.description,
    #     }

    #     for field, value in str_conditions.items():
    #         if value is not None:
    #             query = query.where(field.ilike(f"%{value}%"))

    #     enum_int_conditions = {
    #         DealModel.customer_id: self.customer_id,
    #         DealModel.responsible_id: self.responsible_id,
    #         DealModel.stage: self.stage,
    #     }

    #     for field, value in enum_int_conditions.items():
    #         if value is not None:
    #             query = query.where(field == value)

    #     range_conditions = [
    #         (DealModel.price, operator.ge, self.min_price),
    #         (DealModel.price, operator.le, self.max_price),
    #     ]

    #     for field, op, value in range_conditions:
    #         if value is not None:
    #             query = query.where(op(field, value))

    #     return query