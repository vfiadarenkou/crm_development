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