from sqlalchemy import Column, Integer, String, Boolean
# from backend.app.database import Base
# from sqlalchemy import String, Boolean
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


# class Task(Base):
#   __tablename__ = "tasks"

#   id = Column(Integer, primary_key=True, index=True)
#   title = Column(String(100), nullable=False)
#   description = Column(String, nullable=True)
#   is_completed = Column(Boolean, default=False)

# Changing declare models to modern
class Base(DeclarativeBase):
  pass

class Task(Base):
  __tablename__ = "tasks"

  id: Mapped[int] = mapped_column(primary_key=True, index=True)
  title: Mapped[str] = mapped_column(String(100), nullable=True)
  description: Mapped[str] = mapped_column(nullable=True)
  is_completed: Mapped[bool] = mapped_column(default=False)
