import pytest


@pytest.fixture
def sample_items():
    return [
        {"product_id": 1, "quantity": 2},
        {"product_id": 3, "quantity": 1},
    ]


@pytest.fixture
def sample_user_data():
    return {
        "name": "Test User",
        "email": "test@example.com",
        "role": "user"
    }
