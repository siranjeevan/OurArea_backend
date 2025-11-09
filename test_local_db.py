import os
from app.database import engine, get_db, Base
from app.models import User, Area, Post
from sqlalchemy.orm import sessionmaker

def test_local_database():
    try:
        # Test with local SQLite
        os.environ["DATABASE_URL"] = "sqlite:///./test_area_social.db"
        
        # Create tables
        Base.metadata.create_all(bind=engine)
        print("[SUCCESS] Database tables created successfully")
        
        # Test database session
        SessionLocal = sessionmaker(bind=engine)
        with SessionLocal() as db:
            # Test creating a user
            test_user = User(
                email="test@example.com",
                username="testuser",
                hashed_password="hashedpass",
                name="Test User"
            )
            db.add(test_user)
            db.commit()
            print("[SUCCESS] User created successfully")
            
            # Test querying
            user = db.query(User).filter(User.email == "test@example.com").first()
            if user:
                print(f"[SUCCESS] User retrieved: {user.name} ({user.email})")
            
            # Clean up
            db.delete(user)
            db.commit()
            print("[SUCCESS] User deleted successfully")
        
        print("[SUCCESS] Local database test completed successfully")
        return True
        
    except Exception as e:
        print(f"[ERROR] Database test failed: {e}")
        return False

if __name__ == "__main__":
    print("Testing local database setup...")
    test_local_database()