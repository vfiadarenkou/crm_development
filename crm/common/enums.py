from enum import StrEnum


class UserRole(str, StrEnum):
    ADMIN = "Admin"
    MANAGER = "Manager"
    USER = "User"


class Department(str, StrEnum):
    SALES = "Sales"
    FINANCE = "Finance"
    SUPPORT = "Support"
    DEV = "Dev"
    NONE = "None"


class DealStage(str, StrEnum):
    DRAFT = "Draft"
    NEGOTIATIONS = "Negotiations"
    SIGNED = "Signed"
    CLOSED = "Closed"
