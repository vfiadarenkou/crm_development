
import asyncio
from crm.core.database import AsyncSessionLocal
from crm.modules.customers import crud
from crm.modules.users.schema import UserCreate, UserRoleUpdate
from pydantic import ValidationError
from getpass import getpass

from crm.models.enums import Department, UserRole


async def main():
    print("*** CRM Admin User Creation ***")
    first_name = input("First Name: ").strip()
    last_name = input("Last Name: ").strip()
    email = input("Email: ").strip()
    departments = [d.value for d in Department]
    department = input(f"Department ({'/'.join(departments)}): ").strip()
    password = getpass("Password: ")

    try:
        user_data = UserCreate(
            first_name=first_name,
            last_name=last_name,
            email=email,
            department=department,
            password=password
        )    
    except ValidationError as e:
        print("Validation error creating user:", e)
        return
    
    async with AsyncSessionLocal() as db:
        try:
            user = await crud.create_user(db=db, new_user_data=user_data)
            admin_user = await crud.update_user(
                db=db,
                user_id=user.id,
                new_user_data=UserRoleUpdate(role=UserRole.ADMIN),
            )
            print(f"\nSuccess! Administrator {admin_user.email} (ID: {admin_user.id}) created.")
        except Exception as e:
            print(f"\nError occurred: {e}")


if __name__ == "__main__":
    asyncio.run(main())