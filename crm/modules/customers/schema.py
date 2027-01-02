from typing import Any

from pydantic import BaseModel, ConfigDict, EmailStr, field_validator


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

    @field_validator("name", "phone", "email", "address")
    @classmethod
    def prevent_explicit_null(cls, v: Any) -> Any:
        if v is None:
            raise ValueError("Field cannot be null")
        return v


class CustomerFilter(BaseModel):
    name: str | None = None
    phone: str | None = None
    email: str | None = None
    website: str | None = None
    address: str | None = None
