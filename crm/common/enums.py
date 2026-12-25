from enum import StrEnum


class UserRole(StrEnum):
    ADMIN = "Admin"
    MANAGER = "Manager"
    USER = "User"


class Department(StrEnum):
    SALES = "Sales"
    FINANCE = "Finance"
    SUPPORT = "Support"
    DEV = "Dev"
    NONE = "None"


class DealStage(StrEnum):
    DRAFT = "Draft"
    NEGOTIATIONS = "Negotiations"
    SIGNED = "Signed"
    CLOSED = "Closed"
