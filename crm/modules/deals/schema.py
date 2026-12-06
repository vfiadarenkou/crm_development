from pydantic import BaseModel
from crm.common.enums import DealStage

from crm.modules.deals.models import DealModel

class DealBase(BaseModel):
    name: str
    customer_id: int
    responsible_id: int
    price: int
    stage: DealStage
    description: str | None = None


class DealCreate(DealBase):
    pass


class DealRead(DealBase):
    pass


class DealUpdate(BaseModel):
    name: str | None = None
    customer_id: int | None = None
    responsible_id: int | None = None
    price: int | None = None
    stage: DealStage | None = None
    description: str | None = None


class DealFilter(BaseModel):
    name: str | None = None
    customer: int | None = None
    responsible: int | None = None
    stage: DealStage | None = None
    price: int | None = None
    description: str | None = None

    def apply_filters(self, query):
        str_conditions = {
            DealModel.name: self.name,
            DealModel.description: self.description,
        }

        for field, value in str_conditions.items():
            if value is not None:
                query = query.where(field.ilike(f"%{value}%"))

        enum_int_conditions = {
            DealModel.customer_id: self.customer,
            DealModel.responsible_id: self.responsible,
            DealModel.price: self.price,
            DealModel.stage: self.stage,
        }

        for field, value in enum_int_conditions.items():
            if value is not None:
                query = query.where(field == value)

        return query