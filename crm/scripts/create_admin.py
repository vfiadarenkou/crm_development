


from getpass import getpass

from crm.models.enums import Department


async def main():
    print("*** CRM Admin User Creation ***")
    first_name = input("First Name: ").strip()
    last_name = input("Last Name: ").strip()
    email = input("Email: ").strip()
    departments = [d.value for d in Department]
    department = input(f"Department ({'/'.join(departments)}): ").strip()
    password = getpass("Password: ")

    userd_data = {
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "department": department,
        "password": password,
    }