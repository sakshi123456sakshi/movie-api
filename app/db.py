# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker, DeclarativeBase
# from app.config import settings

# connect_args = {"check_same_thread": False} if settings.DATABASE_URL.startswith("sqlite") else {}
# engine = create_engine(settings.DATABASE_URL, echo=False, future=True, connect_args=connect_args)
# SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)

# class Base(DeclarativeBase):
#     pass

# # Dependency for FastAPI routes
# from contextlib import contextmanager

# @contextmanager
# def get_session():
#     session = SessionLocal()
#     try:
#         yield session
#         session.commit()
#     except Exception:
#         session.rollback()
#         raise
#     finally:
#         session.close()

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.config import settings

connect_args = {"check_same_thread": False} if settings.DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(settings.DATABASE_URL, echo=False, future=True, connect_args=connect_args)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)

class Base(DeclarativeBase):
    pass

# FastAPI dependency — yield a Session object (do NOT use @contextmanager)
def get_session():
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()

