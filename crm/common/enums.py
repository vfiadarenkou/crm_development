from enum import Enum


class UserRole(str, Enum):
    ADMIN = "Admin"
    MANAGER = "Manager"
    USER = "User"


class Department(str, Enum):
    SALES = "Sales"
    FINANCE = "Finance"
    SUPPORT = "Support"
    DEV = "Dev"
    NONE = "None"


class DealStage(str, Enum):
    DRAFT = "Draft"
    NEGOTIATIONS = "Negotiations"
    SIGNED = "Signed"
    CLOSED = "Closed"
