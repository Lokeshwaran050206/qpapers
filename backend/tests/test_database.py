from fastapi.testclient import TestClient
from sqlalchemy import text

from app.db.database import engine
from app.main import app


def test_database_connectivity() -> None:
    with engine.connect() as connection:
        assert connection.execute(text("SELECT 1")).scalar_one() == 1


def test_database_health_check() -> None:
    client = TestClient(app)

    response = client.get("/health/database")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "database": "connected"}
