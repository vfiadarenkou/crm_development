from pydantic import BaseModel, ConfigDict, EmailStr
from crm.models.enums import UserRole, Department


class UserBase(BaseModel):
    first_name: str
    last_name: str
    department: Department 
    email : EmailStr


class UserCreate(UserBase):
    password: str


class UserRead(UserBase):
    id: int
    first_name: str
    last_name: str
    role: str
    department: str
    email: EmailStr
    model_config = ConfigDict(from_attributes=True)


class UserUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    department: str | None = None
    email : EmailStr | None = None
    password: str | None = None


class UserRoleUpdate(BaseModel):
    role: UserRole



class DealFilter(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    department: str | None = None
    email: str | None = None

    def apply_filters(self, query):
        
        conditions = {
            DealModel.Name: self.first_name,
            DealModel.LastName: self.last_name,
            DealModel.Department: self.department,
            DealModel.Email: self.email
        }