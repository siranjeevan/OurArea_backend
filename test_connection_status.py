import os
from app.database import DATABASE_URL, TURSO_AUTH_TOKEN, USE_TURSO

def check_connection_status():
    """Check current database connection status"""
    print("=== Database Connection Status ===")
    print(f"DATABASE_URL: {DATABASE_URL}")
    print(f"TURSO_AUTH_TOKEN set: {'Yes' if TURSO_AUTH_TOKEN else 'No'}")
    print(f"Using Turso: {'Yes' if USE_TURSO else 'No'}")
    
    if DATABASE_URL.startswith("libsql://"):
        if TURSO_AUTH_TOKEN:
            print("[INFO] Turso is configured and ready to use")
            print("[INFO] Currently using local SQLite for compatibility")
            print("[INFO] To test Turso connection, run: python turso_setup.py")
        else:
            print("[WARNING] Turso URL detected but no auth token set")
            print("[INFO] Set TURSO_AUTH_TOKEN environment variable")
    else:
        print("[INFO] Using local SQLite database")
    
    print("\n=== To Connect to Turso ===")
    print("1. Set DATABASE_URL: set DATABASE_URL=libsql://area-jeevith.aws-ap-south-1.turso.io")
    print("2. Set TURSO_AUTH_TOKEN: set TURSO_AUTH_TOKEN=your_token_here")
    print("3. Restart the application")

if __name__ == "__main__":
    check_connection_status()