"""
PostgreSQL database connection and session management.
"""

import os
from typing import Generator
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.ext.declarative import declarative_base

# Database configuration
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:password@localhost:5432/icfp"
)

# Create engine
engine = create_engine(DATABASE_URL, echo=True)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()


def get_db() -> Generator[Session, None, None]:
    """
    Dependency for getting database sessions.
    Yields a session and ensures it's closed after use.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """
    Initialize the database by creating all tables.
    """
    from database.models import Customer, Order, Warehouse
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully.")


def drop_db():
    """
    Drop all database tables.
    Use with caution in production!
    """
    Base.metadata.drop_all(bind=engine)
    print("Database tables dropped.")


if __name__ == "__main__":
    # Test database connection
    try:
        with engine.connect() as connection:
            print("Database connection successful!")
            init_db()
    except Exception as e:
        print(f"Database connection failed: {e}")
        print("Make sure PostgreSQL is running and the connection string is correct.")
