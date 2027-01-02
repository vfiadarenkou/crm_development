import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from crm.modules.customers import crud


@pytest.mark.asyncio
async def test_create_customer(manager_client):
    customer_data = {
        'name': "Test LLC",
        'phone': "123 563 (324)",
        'email': "test_customer@test.com",
        'website': "testcustomer.com",
        'address': "Test St., Test State",
    }

    response = await manager_client.post('/customers', json=customer_data)

    assert response.status_code == 201
    data = response.json()
    assert data["email"] == customer_data["email"]
    assert data["name"] == customer_data["name"]


@pytest.mark.asyncio
async def test_read_customers(manager_client, auth_client, test_customer):
    customer_data2 = {
        'name': "Test LLC2",
        'phone': "123 563 (324)2",
        'email': "test_customer2@test.com",
        'website': "testcustomer2.com",
        'address': "Test St., Test State2",
    }

    create_response = await manager_client.post("/customers", json=customer_data2)
    assert create_response.status_code in (200, 201)

    response = await auth_client.get("/customers")

    assert response.status_code == 200
    data = response.json()
    emails = [customer["email"] for customer in data['items']]
    assert test_customer.email in emails
    assert customer_data2["email"] in emails

    assert data["total"] == 2
    assert data["limit"] == 10
    assert data["offset"] == 0


@pytest.mark.asyncio
async def test_read_customer(auth_client, test_customer):
    customer_id = test_customer.id

    response = await auth_client.get(f'/customers/{customer_id}')

    assert response.status_code == 200
    data = response.json()
    assert data["name"] == test_customer.name
    assert data["email"] == test_customer.email


@pytest.mark.asyncio
async def test_update_customer(manager_client, test_customer):
    customer_id = test_customer.id

    update_data = {
        'name': "Upd Test LLC",
        'phone': "Upd 123 563 (324)",
        'email': "upd_test_customer@test.com",
        'website': "upd_testcustomer.com",
        'address': "upd_Test St., Test State",
    }

    response = await manager_client.patch(f'/customers/{customer_id}', json=update_data)

    assert response.status_code == 200

    get_response = await manager_client.get(f"/customers/{customer_id}")
    data = get_response.json()
    assert data['name'] == update_data['name']
    assert data["website"] == update_data["website"]


@pytest.mark.asyncio
async def test_delete_customer(db_session: AsyncSession, manager_client, test_customer):
    customer_id = test_customer.id

    response = await manager_client.delete(f'/customers/{customer_id}')

    assert response.status_code == 204

    deleted_customer = await crud.get_customer(db=db_session, customer_id=customer_id)
    assert deleted_customer is None


@pytest.mark.asyncio
async def test_update_customer_null_required_fields(manager_client, test_customer):
    customer_id = test_customer.id

    update_data = {
        'name': None,
    }

    response = await manager_client.patch(f'/customers/{customer_id}', json=update_data)

    assert response.status_code == 422



@pytest.mark.asyncio
async def test_update_customer_null_optional_fields(manager_client, test_customer):

    assert test_customer.website is not None
    
    customer_id = test_customer.id

    update_data = {
        'website': None,
    }

    response = await manager_client.patch(f'/customers/{customer_id}', json=update_data)
    assert response.status_code == 200
    data = response.json()
    
    assert data["website"] is None
    assert data["name"] == test_customer.name


@pytest.mark.asyncio
async def test_create_customer_duplicate_conflict(manager_client, test_customer):
    duplicate_data = {
        "name": "Another Company LLC",
        "phone": "+1-555-999-0000",
        "email": test_customer.email,
        "website": "https://another.example.com",
        "address": "42 Second St",
    }

    response = await manager_client.post("/customers", json=duplicate_data)

    assert response.status_code == 409


@pytest.mark.asyncio
async def test_delete_customer_with_deal_conflict(
    manager_client, test_customer, test_deal
):
    assert test_deal.customer_id == test_customer.id

    response = await manager_client.delete(f"/customers/{test_customer.id}")

    assert response.status_code == 409