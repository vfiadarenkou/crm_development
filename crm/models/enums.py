from enum import Enum


class UserRole(str, Enum):
    ADMIN = "admin"
    MANAGER = "manager"
    USER = "user"


class Department(str, Enum):
    SALES = "sales"
    SUPPORT = "support"
    DEV = "dev"
    NONE = "none"


class DealStatus(str, Enum):
    DRAFT = "draft"
    NEGOTIATIONS = "negotiations"
    SIGNED = "signed"
    CLOSED = "closed"
