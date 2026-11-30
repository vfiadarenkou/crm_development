from fastapi import Depends, HTTPException, status
from crm.models.enums import UserRole
from crm.modules.users.models import User

from crm.core.security import get_current_user


class RoleCheck:
    ...