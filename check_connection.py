from app.database import engine, get_db
from app.models import Base
from sqlalchemy import text

try:
    # Test connection
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        print("Database connection successful!")
        
    # Create tables
    Base.metadata.create_all(bind=engine)
    print("Tables created successfully!")
    
    # Check tables
    with engine.connect() as conn:
        tables = conn.execute(text("SELECT name FROM sqlite_master WHERE type='table'"))
        table_names = [row[0] for row in tables]
        print(f"Available tables: {table_names}")
        
except Exception as e:
    print(f"Error: {e}")