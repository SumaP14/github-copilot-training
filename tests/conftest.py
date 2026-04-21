import pytest
from httpx import AsyncClient

from app.main import app as application


@pytest.fixture
def app():
    return application


@pytest.fixture
async def client(app):
    async with AsyncClient(app=app, base_url="http://test") as client:
        yield client