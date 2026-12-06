from pydantic import BaseModel, EmailStr
from crm.modules.customers.models import CustomerModel


class CustomerBase(BaseModel):
    name : str
    phone : str
    email : EmailStr
    website : str | None = None
    address : str


class CustomerCreate(CustomerBase):
    pass


class CustomerRead(CustomerBase):
    pass


class CustomerUpdate(BaseModel):
    name : str | None = None
    phone : str | None = None
    email : EmailStr | None = None
    website : str | None = None
    address : str | None = None


class CustomerFilter(BaseModel):
    name: str | None = None
    phone: str | None = None
    email: str | None = None
    website: str | None = None
    address: str | None = None

    def apply_filters(self, query):
        conditions = {

        }

        for field, condition in conditions.items():
            if field is not None:
                query = query.filter(condition(field))
        return query