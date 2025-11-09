import os
from sqlalchemy import create_engine, text

# Test Turso connection
DATABASE_URL = os.getenv("DATABASE_URL", "libsql://area-jeevith.aws-ap-south-1.turso.io")

try:
    # For Turso, convert to sqlite+libsql:// protocol
    if DATABASE_URL.startswith("libsql://"):
        DATABASE_URL = DATABASE_URL.replace("libsql://", "sqlite+libsql://")
    
    engine = create_engine(DATABASE_URL)
    
    # Test connection
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        print("✅ Database connection successful!")
        print(f"Connected to: {DATABASE_URL}")
        
        # Check if tables exist
        tables_result = conn.execute(text("SELECT name FROM sqlite_master WHERE type='table'"))
        tables = [row[0] for row in tables_result]
        print(f"📋 Existing tables: {tables}")
        
except Exception as e:
    print(f"❌ Database connection failed: {e}")
    print("💡 Make sure you have:")
    print("1. Set DATABASE_URL environment variable")
    print("2. Installed libsql-experimental package")
    print("3. Correct Turso database URL format")