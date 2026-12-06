from pydantic import BaseModel, ConfigDict, EmailStr
from crm.models.enums import UserRole, Department

from crm.modules.users.models import UserModel

from crm.common.enums import UserRole, UserDepartment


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



class UserFilter(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    role: UserRole | None = None
    department: UserDepartment | None = None
    email: str | None = None

    def apply_filters(self, query):

        enum_conditions = {
            UserModel.role: self.role,
            UserModel.department: self.department,
        }

        for field, value in enum_conditions.items():
            if value is not None:
                query = query.where(field == value)

        str_conditions = {
            UserModel.first_name: self.first_name,
            UserModel.last_name: self.last_name,
            UserModel.email: self.email
        }

        for field, value in str_conditions.items():
            if value is not None:
                query = query.where(field.ilike(f"%{value}%"))
        return query