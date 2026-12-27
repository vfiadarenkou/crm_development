import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy import event

from crm.common.enums import DealStage, UserRole
from crm.core.database import Base, get_db
from crm.modules.customers import crud as customer_crud
from crm.modules.customers.schema import CustomerCreate
from crm.modules.deals import crud as deal_crud
from crm.modules.deals.schema import DealCreate
from crm.modules.users import crud as user_crud
from crm.modules.users.schema import UserRoleUpdate
from main import app as application

TEST_BASE_URL = "sqlite+aiosqlite:///:memory:"
engine_test = create_async_engine(TEST_BASE_URL, echo=False)

@event.listens_for(engine_test.sync_engine, "connect")
def set_sqlite_pragma(dbapi_connection, _connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

TestingSessionLocal = async_sessionmaker(expire_on_commit=False, class_=AsyncSession, bind=engine_test)


@pytest.fixture(autouse=True)
async def setup_test_db():
    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest.fixture
async def db_session():
    async with TestingSessionLocal() as session:
        yield session


@pytest.fixture(autouse=True)
def override_dependency(db_session: AsyncSession):
    async def override_get_db():
        yield db_session

    application.dependency_overrides[get_db] = override_get_db
    yield
    application.dependency_overrides.clear()


BASE_URL = "http://test"


@pytest.fixture
async def async_client():
    transport = ASGITransport(app=application)
    async with AsyncClient(transport=transport, base_url=BASE_URL) as client:
        yield client


@pytest.fixture
async def test_user(async_client: AsyncClient):
    user_data = {
        "first_name": "Test",
        "last_name": "User",
        "department": "Finance",
        "email": "user@example.com",
        "password": "12345qqQ!",
    }
    response = await async_client.post("/users", json=user_data)
    user = response.json()
    user["password"] = "12345qqQ!"
    return user


@pytest.fixture
async def auth_client(test_user: dict):
    transport = ASGITransport(app=application)
    async with AsyncClient(transport=transport, base_url=BASE_URL) as client:
        login_data = {
            "username": test_user["email"],
            "password": test_user["password"],
        }
        response = await client.post("/login", data=login_data)
        token = response.json()["access_token"]
        client.headers.update({"Authorization": f"Bearer {token}"})
        yield client


@pytest.fixture
async def test_customer(db_session: AsyncSession):
    customer_data = CustomerCreate(
        name="Test LLC",
        phone="123 563 (324)",
        email="test_customer@test.com",
        website="testcustomer.com",
        address="Test St., Test State",
    )
    return await customer_crud.create_customer(db=db_session, new_customer_data=customer_data)


@pytest.fixture
async def test_deal(db_session: AsyncSession, test_customer, test_user: dict):
    deal_data = DealCreate(
        name="Test deal",
        customer_id=test_customer.id,
        responsible_id=test_user["id"],
        price="100000",
        stage="Draft",
        description="Test desc for deal",
    )
    return await deal_crud.create_deal(db=db_session, new_deal_data=deal_data)


@pytest.fixture
async def test_admin_user(async_client: AsyncClient, db_session: AsyncSession):
    user_data = {
        "first_name": "Test",
        "last_name": "User",
        "department": "Finance",
        "email": "admin_user@example.com",
        "password": "12345qqQ!",
    }
    response = await async_client.post("/users", json=user_data)
    user = response.json()

    await user_crud.update_user(
        db=db_session,
        user_id=user["id"],
        new_user_data=UserRoleUpdate(role=UserRole.ADMIN),
    )

    user["password"] = "12345qqQ!"
    return user


@pytest.fixture
async def test_manager_user(async_client: AsyncClient, db_session: AsyncSession):
    user_data = {
        "first_name": "Test",
        "last_name": "User",
        "department": "Finance",
        "email": "manager_user@example.com",
        "password": "12345qqQ!",
    }
    response = await async_client.post("/users", json=user_data)
    user = response.json()

    await user_crud.update_user(
        db=db_session,
        user_id=user["id"],
        new_user_data=UserRoleUpdate(role=UserRole.MANAGER),
    )

    user["password"] = "12345qqQ!"
    return user


@pytest.fixture
async def admin_client(test_admin_user: dict):
    transport = ASGITransport(app=application)
    async with AsyncClient(transport=transport, base_url=BASE_URL) as client:
        login_data = {
            "username": test_admin_user["email"],
            "password": test_admin_user["password"],
        }
        response = await client.post("/login", data=login_data)
        token = response.json()["access_token"]
        client.headers.update({"Authorization": f"Bearer {token}"})
        yield client


@pytest.fixture
async def manager_client(test_manager_user: dict):
    transport = ASGITransport(app=application)
    async with AsyncClient(transport=transport, base_url=BASE_URL) as client:
        login_data = {
            "username": test_manager_user["email"],
            "password": test_manager_user["password"],
        }
        response = await client.post("/login", data=login_data)
        token = response.json()["access_token"]
        client.headers.update({"Authorization": f"Bearer {token}"})
        yield client


@pytest.fixture
async def five_customers(manager_client):
    """Creation of 5 Customers for testing pagination and filtering"""
    customers = []
    for i in range(5):
        payload = {
            "name": f"Pagi {i}",
            "phone": f"100000{i}",
            "email": f"pagi{i}@test.com",
            "website": f"pagi{i}.com",
            "address": f"Street {i}",
        }
        response = await manager_client.post("/customers", json=payload)
        response.raise_for_status()
        customers.append(response.json())
    return customers


@pytest.fixture
async def five_users(manager_client):
    roles = ["Manager", "User", "Manager", "User", "Manager"]
    departments = ["Sales", "Finance", "Sales", "Finance", "Sales"]
    users = []
    for i in range(5):
        response = await manager_client.post("/users", json={
            "first_name": f"Pagi{i}",
            "last_name": f"Tester{i}",
            "role": roles[i],
            "department": departments[i],
            "email": f"pagi_user{i}@example.com",
            "password": "12345qqQ!",
        })
        response.raise_for_status()
        users.append(response.json())
    return users


@pytest.fixture
async def five_deals(manager_client, test_customer, five_users):
    stages = list(DealStage)
    deals = []
    for i in range(5):
        response = await manager_client.post("/deals", json={
            "name": f"PagiDeal {i}",
            "customer_id": test_customer.id,
            "responsible_id": five_users[i % 2]["id"],
            "price": 1000 * (i + 1),
            "stage": stages[i % len(stages)].value,
            "description": f"Description {i}",
        })
        response.raise_for_status()
        deals.append(response.json())
    return deals
