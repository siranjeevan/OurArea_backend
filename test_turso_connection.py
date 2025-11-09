import os
import asyncio
import libsql_client

# Set your Turso database URL
DATABASE_URL = os.getenv("DATABASE_URL", "libsql://area-jeevith.aws-ap-south-1.turso.io")

async def test_connection():
    try:
        # Test libsql_client connection
        client = libsql_client.create_client(DATABASE_URL)
        
        # Test basic query
        result = await client.execute("SELECT 1 as test")
        print("Database connection successful!")
        print(f"Test query result: {result.rows}")
        
        # Test version query
        version_result = await client.execute("SELECT sqlite_version()")
        version = version_result.rows[0][0] if version_result.rows else "Unknown"
        print(f"SQLite version: {version}")
        
        # Test creating a simple table
        await client.execute("CREATE TABLE IF NOT EXISTS test_table (id INTEGER PRIMARY KEY, name TEXT)")
        print("Table creation test successful")
        
        # Clean up test table
        await client.execute("DROP TABLE IF EXISTS test_table")
        print("Table cleanup successful")
        
        await client.close()
        return True
        
    except Exception as e:
        print(f"Database connection failed: {e}")
        return False

if __name__ == "__main__":
    print("Testing Turso database connection...")
    asyncio.run(test_connection())