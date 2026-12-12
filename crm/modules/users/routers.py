from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from crm.core.database import get_db
from crm.core.permissions import admin_manager_user_permission, admin_permission
from crm.common.enums import UserRole
from crm.modules.users import crud

from .models import UserModel
from .schema import UserCreate, UserRead, UserUpdate, UserRoleUpdate

from crm.modules.users.schema import UserFilter
from crm.common.pagination import PaginationParams, PaginationResponse

router = APIRouter(prefix='/users', tags=["Users"])


@router.post('/create', response_model=UserRead)
async def create_user(new_user_data: UserCreate, db: AsyncSession = Depends(get_db)):
    new_user = await crud.create_user(db=db, new_user_data=new_user_data)
    return new_user


@router.get('', response_model=PaginationResponse[UserRead], dependencies=[Depends(admin_manager_user_permission)])
async def get_users(
    db: AsyncSession = Depends(get_db),
    pagination: PaginationParams = Depends(),
    filters: UserFilter = Depends()
):
    users, total = await crud.get_users(db=db, pagination=pagination, filters=filters)
    return {
        'items': users,
        'total': total,
        'limit': pagination.limit,
        'offset': pagination.offset
    }


@router.get('/{user_id}', response_model=UserRead, dependencies=[Depends(admin_manager_user_permission)])
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):
    user = await crud.get_user(db=db, user_id=user_id)

    if user:
        return user
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )


@router.put('/{user_id}/update', response_model=UserRead)
async def update_user(
    user_id: int,
    new_user_data: UserUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: UserModel = Depends(admin_manager_user_permission),
):
    if current_user.id != user_id and current_user.role != UserRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only update data of your own account!",
        )

    updated_user = await crud.update_user(db=db, user_id=user_id, new_user_data=new_user_data)

    if updated_user:
        return updated_user
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )


@router.delete('/{user_id}/delete')
async def delete_user(
    user_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: UserModel = Depends(admin_manager_user_permission),
):
    if current_user.id != user_id and current_user.role != UserRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only delete your own account!",
        )

    user = await crud.get_user(db=db, user_id=user_id)

    if user:
        await crud.delete_user(db=db, user_id=user_id)
        return
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )


@router.put('/{user_id}/role',response_model=UserRead, dependencies=[Depends(admin_permission)])
async def user_role(        
    user_id: int,
    upd_role: UserRoleUpdate,
    db: AsyncSession = Depends(get_db),
):

    updated_user = await crud.update_user(db=db, user_id=user_id, new_user_data=upd_role)

    if updated_user:
        return updated_user
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )