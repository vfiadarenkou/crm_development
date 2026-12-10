import pytest


# ----------------- Filters ---------------------
@pytest.mark.asyncio
async def test_filter_by_name(auth_client, five_customers):
    response = await auth_client.get("/customers", params={"name": "pAgI"})
    data = response.json()

    assert data["total"] == len(five_customers)
    assert all("pagi" in c["name"].lower() for c in data["items"])


@pytest.mark.asyncio
async def test_filter_by_exact_name(auth_client, many_customers):
    target = many_customers[3]
    response = await auth_client.get("/customers", params={"name": target["name"]})
    data = response.json()

    assert data["total"] == 1
    assert data["items"][0]["id"] == target["id"]


@pytest.mark.asyncio
async def test_multiple_filters_combined(auth_client, many_customers):
    target = many_customers[3]
    response = await auth_client.get(
        "/customers", params={"name": "Pagi", "email": target["email"]}
    )
    data = response.json()

    assert data["total"] == 1
    assert data["items"][0]["id"] == target["id"]
    

#_---------------- Pagination ---------------------
@pytest.mark.asyncio
async def test_pagination(auth_client, five_customers):
    ...