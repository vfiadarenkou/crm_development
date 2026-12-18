import pytest


@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("method", "url", "payload"),
    [
        # User can't CREATE, UPDATE, DELETE Customer
        (
            "POST",
            "/customers/create",
            {
                "name": "Forbidden LLC",
                "phone": "123",
                "email": "forbidden@test.com",
                "website": "forbidden.com",
                "address": "Forbidden St.",
            },
        ),
        (
            "PUT",
            "/customers/1/update",
            {
                "name": "Upd LLC",
                "phone": "123",
                "email": "upd@test.com",
                "website": "upd.com",
                "address": "Upd St.",
            },
        ),
        ("DELETE", "/customers/1/delete", None),

        # User can't CREATE, UPDATE, DELETE Deal
        (
            "POST",
            "/deals/create",
            {
                "name": "Forbidden Deal",
                "customer_id": 1,
                "responsible_id": 1,
                "price": "5000",
                "stage": "Draft",
                "description": "Desc",
            },
        ),
        (
            "PATCH",
            "/deals/1/update",
            {
                "name": "Upd Deal",
                "customer_id": 1,
                "responsible_id": 1,
                "price": "5000",
                "stage": "Draft",
                "description": "Desc",
            },
        ),
        ("DELETE", "/deals/1/delete", None),
    ],
)
async def test_user_forbidden_actions(auth_client, test_customer, test_deal, method, url, payload):
    response = await auth_client.request(method=method, url=url, json=payload)
    assert response.status_code == 403


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "url",
    [
        "/customers",
        "/customers/1",
        "/deals",
        "/deals/1",
        "/users",
        "/users/1",
    ],
)
async def test_user_allowed_read_actions(auth_client, test_customer, test_deal, url):
    response = await auth_client.get(url)
    assert response.status_code == 200


@pytest.mark.asyncio
async def test_user_can_modify_self(auth_client, test_user):
    own_id = test_user["id"]

    upd_res = await auth_client.put(f"/users/{own_id}/update", json={"first_name": "SelfUpdated"})
    assert upd_res.status_code == 200
    assert upd_res.json()["first_name"] == "SelfUpdated"

    del_res = await auth_client.delete(f"/users/{own_id}/delete")
    assert del_res.status_code == 200


@pytest.mark.asyncio
async def test_admin_can_modify_other_user(admin_client, test_user):
    user_id = test_user["id"]

    upd_res = await admin_client.put(f"/users/{user_id}/update", json={"first_name": "AdminUpdated"})
    assert upd_res.status_code == 200
    assert upd_res.json()["first_name"] == "AdminUpdated"

    del_res = await admin_client.delete(f"/users/{user_id}/delete")
    assert del_res.status_code == 200


@pytest.mark.asyncio
async def test_user_cannot_modify_other_user(auth_client, test_admin_user):
    other_id = test_admin_user["id"]

    upd_res = await auth_client.put(f"/users/{other_id}/update", json={"first_name": "Hacked"})
    del_res = await auth_client.delete(f"/users/{other_id}/delete")

    assert upd_res.status_code == 403
    assert del_res.status_code == 403


@pytest.mark.asyncio
async def test_manager_cannot_modify_other_user(manager_client, test_admin_user):
    other_id = test_admin_user["id"]

    upd_res = await manager_client.put(f"/users/{other_id}/update", json={"first_name": "Hacked"})
    del_res = await manager_client.delete(f"/users/{other_id}/delete")

    assert upd_res.status_code == 403
    assert del_res.status_code == 403