from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker, Session
from collections.abc import Generator

from app.config import settings

# echo = True prints the exact SQL queries SQLAlchemy generates

engine = create_engine(settings.database_url, echo=False)
print("Engine started")

SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


class Base(DeclarativeBase):
    """ Base class that all ORM moduels inherit from"""
    pass

def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()