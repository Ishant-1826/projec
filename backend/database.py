"""
Kisan Setu - Database Connection & Session Management
=====================================================
Supports PostgreSQL via DATABASE_URL environment variable with automatic
fallback to SQLite for local development and SIH prototype demonstration.
"""

import os
import shutil
import sys
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Ensure root workspace is on python sys.path so schema.py can be imported cleanly
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from schema import Base

DEFAULT_SQLITE_FILE = ROOT_DIR / "kisan_setu.db"


def _resolve_database_url() -> str:
    """Resolve DATABASE_URL with support for SQLITE_DB_PATH (e.g. Render Persistent Disk)."""
    env_url = os.getenv("DATABASE_URL", "").strip()
    if env_url:
        if env_url.startswith("postgres://"):
            env_url = env_url.replace("postgres://", "postgresql://", 1)
        return env_url

    sqlite_path_env = os.getenv("SQLITE_DB_PATH", "").strip()
    target_path = Path(sqlite_path_env) if sqlite_path_env else DEFAULT_SQLITE_FILE

    # Ensure target directory exists (e.g. /var/data on Render Persistent Disk)
    target_path.parent.mkdir(parents=True, exist_ok=True)

    # Seed persistent disk from bundled initial DB only if target DB does not exist yet
    if sqlite_path_env and not target_path.exists() and DEFAULT_SQLITE_FILE.exists():
        shutil.copy2(DEFAULT_SQLITE_FILE, target_path)

    return f"sqlite:///{target_path.as_posix()}"


DATABASE_URL = _resolve_database_url()

# SQLite requires specific connect_args for multithreading
connect_args = {}
if DATABASE_URL.startswith("sqlite"):
    connect_args = {"check_same_thread": False}

engine = create_engine(DATABASE_URL, connect_args=connect_args, echo=False)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_db():
    """Initializes tables in database according to SQLAlchemy schema."""
    Base.metadata.create_all(bind=engine)


def get_db():
    """FastAPI dependency for yielding database session with auto-closure."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
