import pytest


# ----------------- Filters ---------------------
@pytest.mark.asyncio
async def test_filter_by_name(auth_client, five_customers):
    response = await auth_client.get("/customers", params={"name": "pAgI"})
    data = response.json()

    assert data["total"] == len(five_customers)
    assert all("pagi" in c["name"].lower() for c in data["items"])



#_---------------- Pagination ---------------------
@pytest.mark.asyncio
async def test_pagination(auth_client, five_customers):
    ...