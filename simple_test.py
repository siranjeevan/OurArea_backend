import os
import libsql_experimental

# Test direct libSQL connection
DATABASE_URL = os.getenv("DATABASE_URL", "libsql://area-jeevith.aws-ap-south-1.turso.io")

try:
    # Use libsql_experimental directly
    conn = libsql_experimental.connect(DATABASE_URL)
    cursor = conn.cursor()
    
    # Test query
    cursor.execute("SELECT 1")
    result = cursor.fetchone()
    print("Database connection successful!")
    print(f"Test query result: {result}")
    
    # Check tables
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = cursor.fetchall()
    print(f"Tables: {[table[0] for table in tables]}")
    
    conn.close()
    
except Exception as e:
    print(f"Connection failed: {e}")
    print("Check your DATABASE_URL environment variable")