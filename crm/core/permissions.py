from fastapi import Depends, HTTPException, status
from crm.models.enums import UserRole
from crm.modules.users.models import UserModel

from crm.core.security import get_current_user


class RoleCheck:
    def __init__(self, role_matrix: list[UserRole]):
        self.role_matrix = role_matrix

    def __call__(self, current_user: UserModel = Depends(get_current_user)) -> UserModel: #to be called as function in Depends
        if current_user.role not in self.role_matrix:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied",
            )
        return current_user


#roles shortcuts
admin_permission = RoleCheck([UserRole.ADMIN])
admin_manager_permission = RoleCheck([UserRole.ADMIN, UserRole.MANAGER])
admin_manager_user_permission = RoleCheck([UserRole.ADMIN, UserRole.MANAGER, UserRole.USER])
