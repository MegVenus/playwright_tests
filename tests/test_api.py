import pytest

from playwright.sync_api import APIRequestContext

@pytest.fixture(scope="session")
def api_context(playwright) -> APIRequestContext:
    """Fixture to set up a reusable API request context with a base URL."""
    request_context = playwright.request.new_context(
        base_url="https://jsonplaceholder.typicode.com"
    )
    yield request_context
    request_context.dispose()

def test_get_users(api_context: APIRequestContext):
    """Test standard GET request to fetch users."""
    response = api_context.get("/users/1")
    
    assert response.ok
    assert response.status == 200
    
    response_json = response.json()
    assert response_json["id"] == 1
    assert "name" in response_json

def test_create_post(api_context: APIRequestContext):
    """Test POST request to create a new resource."""
    payload = {
        "title": "Automating API Tests",
        "body": "Using Playwright with Python is incredibly powerful.",
        "userId": 1
    }
    
    response = api_context.post("/posts", data=payload)
    
    assert response.status == 201
    response_json = response.json()
    assert response_json["title"] == payload["title"]
    assert response_json["userId"] == payload["userId"]
