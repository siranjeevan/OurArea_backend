from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./area_social.db")
TURSO_AUTH_TOKEN = os.getenv("TURSO_AUTH_TOKEN")

# Check if using Turso
USE_TURSO = DATABASE_URL.startswith("libsql://") and TURSO_AUTH_TOKEN

if USE_TURSO:
    print(f"[INFO] Using Turso database: {DATABASE_URL}")
    try:
        import libsql_client
        # Use Turso with libsql
        engine = create_engine(
            f"{DATABASE_URL}?authToken={TURSO_AUTH_TOKEN}",
            module=libsql_client.dbapi2,
            connect_args={"check_same_thread": False}
        )
    except ImportError:
        print("[WARNING] libsql_client not available, falling back to SQLite")
        engine = create_engine("sqlite:///./area_social.db", connect_args={"check_same_thread": False})
else:
    print(f"[INFO] Using local SQLite: {DATABASE_URL}")
    engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()