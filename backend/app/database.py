# Database will contain:
# Database connection
# Engine
# Session
# .env (information)


from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
# from sqlalchemy.orm import declarative_base
from dotenv import load_dotenv
import os

from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(env_path, override=True)

# load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

# Username, password, database
DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
  # autocommit=False, deprecated: this is automatic in modern
  autoflush=False, # does not automatically send pending changes 
  bind=engine
)

# add() - put SQL statement on stage
# query().filter().first() - query using the Task model, filter and first match
# flush() - sends the SQL statement pending to the database
# commit() - finalize the transaction
# rollback() - withdraw the transaction

# Old way
# Base = declarative_base()


def get_db():
  db = SessionLocal()

  try: 
    yield db
  finally:
    db.close()

