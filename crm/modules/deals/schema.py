from pydantic import BaseModel
from crm.common.enums import DealStage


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
        ...