import pytest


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
