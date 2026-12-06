from pydantic import BaseModel
from crm.models.enums import DealStage


class DealBase(BaseModel):
    name: str
    customer_id: int #ENUM
    responsible_id: int #ENUM
    price: int
    stage: DealStage
    description: str | None = None


class DealCreate(DealBase):
    pass


class DealRead(DealBase):
    pass


class DealUpdate(BaseModel):
    name: str | None = None
    customer_id: int | None = None #ENUM
    responsible_id: int | None = None #ENUM
    price: int | None = None
    stage: str | None = None # ENUM
    description: str | None = None


class DealFilter(BaseModel):
    ...

    def apply_filters(self, query):
        ...