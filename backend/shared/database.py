from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from typing import Generator

Base = declarative_base()

engine = None
SessionLocal = None


def init_db(database_url: str) -> None:
    global engine, SessionLocal
    engine = create_engine(database_url, pool_pre_ping=True)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)


def get_db() -> Generator:
    if SessionLocal is None:
        raise RuntimeError("Database not initialized. Call init_db first.")
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
