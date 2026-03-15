import pytest
from httpx import AsyncClient, ASGITransport
from unittest.mock import AsyncMock, patch

from main import app
from database import get_db

async def override_get_db():
    mock_db = AsyncMock()
    yield mock_db

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture
async def async_client():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        yield client

@pytest.mark.asyncio
async def test_create_journal_validation_error(async_client: AsyncClient):
    response = await async_client.post("/api/journal", json={
        "userId": "", 
        "ambience": "forest", 
        "text": "hi" # Too short, fails min_length=5
    })
    assert response.status_code == 422
    assert "text" in response.text

@pytest.mark.asyncio
@patch("routes.journal_routes.analyze_journal", new_callable=AsyncMock)
async def test_analyze_journal(mock_analyze, async_client: AsyncClient):
    mock_analyze.return_value = {
        "emotion": "Happy", 
        "keywords": ["test", "joy"], 
        "summary": "This is a test summary."
    }
    
    response = await async_client.post("/api/journal/analyze", json={
        "text": "I am feeling great today!"
    })
    
    assert response.status_code == 200
    data = response.json()
    assert data["emotion"] == "Happy"
    assert "joy" in data["keywords"]
    mock_analyze.assert_called_once_with("I am feeling great today!")

@pytest.mark.asyncio
async def test_analyze_journal_empty_text(async_client: AsyncClient):
    response = await async_client.post("/api/journal/analyze", json={
        "text": ""
    })
    assert response.status_code == 400
