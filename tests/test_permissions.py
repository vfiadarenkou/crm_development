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
