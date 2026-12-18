import pytest


@pytest.mark.asyncio
@pytest.mark.parametrize(("method", "url", "object_data"),
    [
        #Users
        ("GET", "/users/99999", None),
        ("PATCH", "/users/99999/update", {"first_name": "Ghost"}),
        ("DELETE", "/users/99999/delete", None),

        #Customers
        ("GET", "/customers/99999", None),
        (
            "PATCH",
            "/customers/99999/update",
            {
                "name": "Ghost LLC",
                "phone": "123",
                "email": "ghost@test.com",
                "website": "ghost.com",
                "address": "Ghost St.",
            },
        ),
        ("DELETE", "/customers/99999/delete", None),
                
        # Deals
        ("GET", "/deals/99999", None),
        (
            "PATCH",
            "/deals/99999/update",
            {
                "name": "Ghost Deal",
                "customer_id": 1,
                "responsible_id": 1,
                "price": "1000",
                "stage": "Draft",
                "description": "Ghost",
            },
        ),
        ("DELETE", "/deals/99999/delete", None),
    ],)
async def test_entity_not_found(admin_client, method: str, url: str, object_data: dict | None):
    response = await admin_client.request(method=method, url=url, json=object_data)
    assert response.status_code == 404