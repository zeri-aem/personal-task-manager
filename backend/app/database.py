# Database will contain:
# Database connection
# Engine
# Session
# .env (information)


from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Username, password, database
DATABASE_URL = "postgresql://username:password@localhost:5432/task_manager"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
  # autocommit=False, deprecated: this is automatic in modern
  autoflush=False,
  bind=engine
)

# add() - put SQL statement on stage
# flush() - sends the SQL statement pending to the database
# commit() - finalize the transaction
# rollback() - withdraw the transaction

Base = declarative_base()


def get_db():
  db = SessionLocal()

  try: 
    yield db
  finally:
    db.close()

