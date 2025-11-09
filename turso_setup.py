import os
import asyncio
import libsql_client

# Turso configuration
TURSO_DATABASE_URL = "libsql://area-jeevith.aws-ap-south-1.turso.io"
TURSO_AUTH_TOKEN = os.getenv("TURSO_AUTH_TOKEN")  # You need to set this

async def test_turso_connection():
    """Test Turso database connection"""
    try:
        if not TURSO_AUTH_TOKEN:
            print("[ERROR] TURSO_AUTH_TOKEN environment variable not set")
            print("Please set it with: set TURSO_AUTH_TOKEN=your_token_here")
            return False
            
        # Create Turso client
        client = libsql_client.create_client(
            url=TURSO_DATABASE_URL,
            auth_token=TURSO_AUTH_TOKEN
        )
        
        # Test connection
        result = await client.execute("SELECT 1 as test")
        print("[SUCCESS] Turso connection successful!")
        print(f"Test result: {result.rows}")
        
        # Test creating tables (basic structure)
        await client.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                email TEXT UNIQUE,
                username TEXT UNIQUE,
                hashed_password TEXT,
                name TEXT,
                avatar TEXT,
                bio TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        print("[SUCCESS] Users table created/verified")
        
        await client.close()
        return True
        
    except Exception as e:
        print(f"[ERROR] Turso connection failed: {e}")
        return False

def setup_turso_env():
    """Setup instructions for Turso"""
    print("=== Turso Setup Instructions ===")
    print("1. Install Turso CLI: https://docs.turso.tech/cli/installation")
    print("2. Login: turso auth login")
    print("3. Get your auth token: turso auth token")
    print("4. Set environment variable:")
    print("   Windows: set TURSO_AUTH_TOKEN=your_token_here")
    print("   Linux/Mac: export TURSO_AUTH_TOKEN=your_token_here")
    print("5. Run this script again to test connection")

if __name__ == "__main__":
    if not TURSO_AUTH_TOKEN:
        setup_turso_env()
    else:
        asyncio.run(test_turso_connection())