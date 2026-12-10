import pytest


# ----------------- Filters ---------------------
@pytest.mark.asyncio
async def test_filter_by_name(auth_client, five_customers):
    response = await auth_client.get("/customers", params={"name": "pAgI"})
    data = response.json()

    assert data["total"] == len(five_customers)
    assert all("pagi" in c["name"].lower() for c in data["items"])


@pytest.mark.asyncio
async def test_filter_by_exact_name(auth_client, five_customers):
    target = five_customers[3]
    response = await auth_client.get("/customers", params={"name": target["name"]})
    data = response.json()

    assert data["total"] == 1
    assert data["items"][0]["id"] == target["id"]


@pytest.mark.asyncio
async def test_multiple_filters_combined(auth_client, five_customers):
    target = five_customers[3]
    response = await auth_client.get(
        "/customers", params={"name": "Pagi", "email": target["email"]}
    )
    data = response.json()

    assert data["total"] == 1
    assert data["items"][0]["id"] == target["id"]


@pytest.mark.asyncio
async def test_without_filters(auth_client, five_customers):
    no_filters = (await auth_client.get("/customers")).json()
    only_pagination = (await auth_client.get("/customers", params={"limit": 10})).json()

    assert no_filters["total"] == 5


@pytest.mark.asyncio
@pytest.mark.parametrize("field", ["name", "email", "phone", "website", "address"])
async def test_filter_by_complicated_field(auth_client, five_customer, field)
    target = five_customer[1]
    response = await auth_client.get("/customers", params={field: target[field]})

    data = response.json()
    
    assert data["total"] == 1
    assert data["items"][0]["id"] == target["id"]


#_---------------- Pagination ---------------------
@pytest.mark.asyncio
async def test_pagination(auth_client, five_customers):
    ...