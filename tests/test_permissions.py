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
            "PUT",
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
async def test_user_forbidden_actions(auth_client, method, url, payload):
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