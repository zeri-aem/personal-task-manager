import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from backend.app.main import app
from backend.app.models import Base
from backend.app.database import get_db

# Create a separate in-memory SQLite database for testing
SQLALCHEMY_DATABASE_URL = "sqlite://"

engine = create_engine(
  SQLALCHEMY_DATABASE_URL,
  connect_args={"check_same_thread": False},
  poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
  autoflush=False,
  bind=engine
)

# Database fixture
@pytest.fixture()
def db_session():
  Base.metadata.create_all(bind=engine)

  db = TestingSessionLocal()

  try:
    yield db
  finally:
    db.close()
    Base.metadata.drop_all(bind=engine)

# API Client fixture
@pytest.fixture()
def client(db_session):
  def override_get_db():
    yield db_session

  app.dependency_overrides[get_db] = override_get_db

  with TestClient(app) as test_client:
    yield test_client

  app.dependency_overrides.clear()