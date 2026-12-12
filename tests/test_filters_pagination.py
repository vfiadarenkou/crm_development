import pytest


# ----------------- Common Response Data ---------------------
@pytest.mark.asyncio
async def test_response_structure_customers(auth_client, five_customers):
    response = await auth_client.get("/customers")
    assert response.status_code == 200

    items = response.json()["items"][0]

    data = response.json()

    assert set(items) == {"id", "name", "email", "phone", "website", "address"}
    assert set(data) == {"items", "total", "limit", "offset"}
    assert data["limit"] == 10
    assert data["offset"] == 0


@pytest.mark.asyncio
async def test_response_structure_users(auth_client, five_users):
    response = await auth_client.get("/users")
    assert response.status_code == 200

    items = response.json()["items"][0]

    data = response.json()

    assert set(items) == {"id", "first_name", "last_name", "role", "department", "email"}
    assert set(data) == {"items", "total", "limit", "offset"}
    assert data["limit"] == 10
    assert data["offset"] == 0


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

    assert no_filters["total"] == len(five_customers)
    assert only_pagination["total"] == len(five_customers)


@pytest.mark.asyncio
@pytest.mark.parametrize("field", ["name", "email", "phone", "website", "address"])
async def test_filter_by_each_field(auth_client, five_customers, field): 
    target = five_customers[1]
    response = await auth_client.get("/customers", params={field: target[field]})

    data = response.json()
    
    assert data["total"] == 1
    assert data["items"][0]["id"] == target["id"]


@pytest.mark.asyncio
async def test_filter_no_matches(auth_client, five_customers):
    response = await auth_client.get("/customers", params={"name": "no_such_name_xyz"})
    data = response.json()

    assert response.status_code == 200
    assert data["items"] == []
    assert data["total"] == 0


@pytest.mark.asyncio
async def test_filter_with_pagination_total_reflects_filter(auth_client, five_customers):
    response = await auth_client.get(
        "/customers", params={"name": "Pagi", "limit": 2}
    )
    data = response.json()

    assert len(data["items"]) == 2
    assert data["total"] == len(five_customers)


@pytest.mark.asyncio
async def test_multiple_filters_conflicting_return_empty(auth_client, five_customers):
    response = await auth_client.get(
        "/customers",
        params={"email": five_customers[0]["email"], "name": five_customers[1]["name"]},
    )
    data = response.json()

    assert data["items"] == []
    assert data["total"] == 0


#---------------- Pagination ---------------------


ENDPOINTS = ["/customers", "/users", "/deals"]

@pytest.mark.asyncio
@pytest.mark.parametrize("url", ENDPOINTS)
@pytest.mark.parametrize("params", [
    {"limit": 0},
    {"limit": 101},
    {"limit": -5},
    {"offset": -1},
    {"limit": "abc"},
    {"offset": "abc"},
])
async def test_invalid_pagination_params(auth_client, url, params):
    response = await auth_client.get(url, params=params)

    assert response.status_code == 422


@pytest.mark.asyncio
@pytest.mark.parametrize("url", ENDPOINTS)
async def test_limit_and_offset_consistent(
    auth_client, url, five_customers, five_users, five_deals
):
    full = (await auth_client.get(url, params={"limit": 100})).json()["items"]
    page = (await auth_client.get(url, params={"limit": 2, "offset": 1})).json()

    assert [x["id"] for x in page["items"]] == [x["id"] for x in full[1:3]]
    assert page["limit"] == 2
    assert page["offset"] == 1


@pytest.mark.asyncio
@pytest.mark.parametrize("url", ENDPOINTS)
async def test_total_not_affected_by_limit(
    auth_client, url, five_customers, five_users, five_deals
):
    data = (await auth_client.get(url, params={"limit": 1})).json()

    assert len(data["items"]) == 1
    assert data["total"] >= 5


@pytest.mark.asyncio
async def test_default_limit(auth_client, five_customers):
    response = await auth_client.get("/customers")
    data = response.json()

    assert len(data["items"]) <= data["limit"]


async def test_offset_limit(auth_client, five_customers):
    response = await auth_client.get(
        "/customers", params={"name": "Pagi", "limit": 2, "offset": 1}
    )
    data = response.json()

    expected_ids = [c["id"] for c in five_customers[1:3]]
    assert [c["id"] for c in data["items"]] == expected_ids
    assert data["limit"] == 2
    assert data["offset"] == 1


async def test_offset_over_total(auth_client, five_customers):
    response = await auth_client.get("/customers", params={"offset": 1000})
    data = response.json()

    assert response.status_code == 200
    assert data["items"] == []
    assert data["total"] >= len(five_customers)


async def test_all_pages_cover_all_items(auth_client, five_customers):
    collected = []
    for offset in range(0, len(five_customers), 2):
        response = await auth_client.get(
            "/customers", params={"name": "Pagi", "limit": 2, "offset": offset}
        )
        collected.extend(c["id"] for c in response.json()["items"])

    assert collected == [c["id"] for c in five_customers]


async def test_ordered_by_id(auth_client, five_customers):
    response = await auth_client.get("/customers")
    ids = [c["id"] for c in response.json()["items"]]

    assert ids == sorted(ids)


async def test_last_page_is_partial(auth_client, five_customers):
    response = await auth_client.get(
        "/customers", params={"name": "Pagi", "limit": 2, "offset": 4}
    )
    data = response.json()

    assert len(data["items"]) == 1
    assert data["items"][0]["id"] == five_customers[4]["id"]


#----------------------------- Secrets ---------------------

PASSWORD = "12345qqQ!"

@pytest.mark.asyncio
async def test_users_list_does_not_expose_password(auth_client, five_users):
    response = await auth_client.get("/users", params={"limit": 100})
    items = response.json()["items"]

    for user in items:
        assert not any("password" in key.lower() for key in user)
        assert not any("hash" in key.lower() for key in user)
    assert PASSWORD not in response.text


@pytest.mark.asyncio
async def test_user_create_response_does_not_expose_password(five_users):
    for user in five_users:
        assert not any("password" in key.lower() for key in user)
        assert not any("hash" in key.lower() for key in user)


#----------------------------- Filters of specific model fields ---------------------

@pytest.mark.asyncio
async def test_users_filter_by_role(auth_client, five_users):
    expected = {u["id"] for u in five_users if u["role"] == "Manager"}
    others = {u["id"] for u in five_users if u["role"] != "Manager"}

    response = await auth_client.get("/users", params={"role": "Manager", "limit": 100})
    items = response.json()["items"]
    returned = {u["id"] for u in items}

    assert expected <= returned
    assert returned.isdisjoint(others)
    assert all(u["role"] == "Manager" for u in items)


@pytest.mark.asyncio
async def test_users_filter_by_department(auth_client, five_users):
    expected = {u["id"] for u in five_users if u["department"] == "Finance"}
    others = {u["id"] for u in five_users if u["department"] != "Finance"}

    response = await auth_client.get("/users", params={"department": "Finance", "limit": 100})
    items = response.json()["items"]
    returned = {u["id"] for u in items}

    assert expected <= returned
    assert returned.isdisjoint(others)
    assert all(u["department"] == "Finance" for u in items)


@pytest.mark.asyncio
async def test_users_filter_role_and_department_combined(auth_client, five_users):
    expected = {
        u["id"] for u in five_users
        if u["role"] == "Manager" and u["department"] == "Sales"
    }
    others = {u["id"] for u in five_users} - expected

    response = await auth_client.get(
        "/users", params={"role": "Manager", "department": "Sales", "limit": 100}
    )
    returned = {u["id"] for u in response.json()["items"]}

    assert expected <= returned
    assert returned.isdisjoint(others)


#----------------------------- Deals filters ---------------------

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