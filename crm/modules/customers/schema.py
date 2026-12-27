from pydantic import BaseModel, ConfigDict, EmailStr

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
    id: int
    model_config = ConfigDict(from_attributes=True)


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
            CustomerModel.name: self.name,
            CustomerModel.phone: self.phone,
            CustomerModel.email: self.email,
            CustomerModel.website: self.website,
            CustomerModel.address: self.address,
        }

        for field, value in conditions.items():
            if value is not None:
                query = query.where(field.ilike(f"%{value}%"))
        return query
