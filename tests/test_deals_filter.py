import pytest


@pytest.mark.asyncio
async def test_response_structure_deals(auth_client, five_deals):
    response = await auth_client.get("/deals")
    assert response.status_code == 200

    items = response.json()["items"][0]

    data = response.json()

    assert set(items) == {"id", "name", "customer_id", "responsible_id", "price", "stage", "description", "created_at"}
    assert set(data) == {"items", "total", "limit", "offset"}
    assert data["limit"] == 10
    assert data["offset"] == 0


@pytest.mark.asyncio
async def test_deals_filter_by_stage(auth_client, five_deals):
    target = five_deals[0]["stage"]
    expected = {d["id"] for d in five_deals if d["stage"] == target}

    response = await auth_client.get("/deals", params={"stage": target, "limit": 100})
    items = response.json()["items"]

    assert expected <= {d["id"] for d in items}
    assert all(d["stage"] == target for d in items)



@pytest.mark.asyncio
async def test_deals_filter_by_responsible_id(auth_client, five_deals):
    target = five_deals[0]["responsible_id"]
    expected = {d["id"] for d in five_deals if d["responsible_id"] == target}

    response = await auth_client.get(
        "/deals", params={"responsible_id": target, "limit": 100}
    )
    items = response.json()["items"]

    assert expected <= {d["id"] for d in items}
    assert all(d["responsible_id"] == target for d in items)


@pytest.mark.asyncio
async def test_deals_filter_by_price_range(auth_client, five_deals):
    low, high = 2000, 4000
    expected = {d["id"] for d in five_deals if low <= d["price"] <= high}

    response = await auth_client.get(
        "/deals", params={"min_price": low, "max_price": high, "limit": 100}
    )
    items = response.json()["items"]

    assert expected <= {d["id"] for d in items}
    assert all(low <= d["price"] <= high for d in items)


@pytest.mark.asyncio
async def test_deals_filter_invalid_stage(auth_client, five_deals):
    response = await auth_client.get("/deals", params={"stage": "no_such_stage"})

    assert response.status_code == 422


@pytest.mark.asyncio
async def test_deals_filter_no_matches(auth_client, five_deals):
    response = await auth_client.get("/deals", params={"customer_id": 999999})
    data = response.json()

    assert data["items"] == []
    assert data["total"] == 0
