from sqlalchemy.orm import Session
from app.database import engine, get_db
from app.models import Area, User, Post, UserLocation
from app.auth import get_password_hash
from datetime import datetime, timedelta

def seed_areas():
    db = next(get_db())
    
    # Check if areas already exist
    if db.query(Area).count() > 0:
        print("Areas already exist")
        return
    
    areas = [
        Area(name="Koramangala", latitude=12.9352, longitude=77.6245, radius=2000),
        Area(name="Indiranagar", latitude=12.9719, longitude=77.6412, radius=2000),
        Area(name="Whitefield", latitude=12.9698, longitude=77.7500, radius=3000),
        Area(name="HSR Layout", latitude=12.9082, longitude=77.6476, radius=2000),
        Area(name="Jayanagar", latitude=12.9237, longitude=77.5838, radius=2000)
    ]
    
    for area in areas:
        db.add(area)
    
    db.commit()
    print(f"Added {len(areas)} areas")

def seed_users():
    db = next(get_db())
    
    # Check if users already exist
    if db.query(User).count() > 0:
        print("Users already exist")
        return
    
    users_data = [
        {"email": "john@example.com", "username": "john_doe", "name": "John Doe", "password": "password123"},
        {"email": "jane@example.com", "username": "jane_smith", "name": "Jane Smith", "password": "password123"},
        {"email": "mike@example.com", "username": "mike_wilson", "name": "Mike Wilson", "password": "password123"}
    ]
    
    for user_data in users_data:
        user = User(
            email=user_data["email"],
            username=user_data["username"],
            name=user_data["name"],
            hashed_password=get_password_hash(user_data["password"]),
            bio=f"Hello, I'm {user_data['name']}!"
        )
        db.add(user)
    
    db.commit()
    print(f"Added {len(users_data)} users")

def seed_posts():
    db = next(get_db())
    
    # Check if posts already exist
    if db.query(Post).count() > 0:
        print("Posts already exist")
        return
    
    users = db.query(User).all()
    areas = db.query(Area).all()
    
    if not users or not areas:
        print("Need users and areas first")
        return
    
    posts_data = [
        {
            "title": "Weekend Cricket Match",
            "content": "Join us for a friendly cricket match this weekend at the local ground. All skill levels welcome!",
            "author_id": users[0].id,
            "area_id": areas[0].id,
            "event_date": datetime.now() + timedelta(days=2),
            "max_participants": 22
        },
        {
            "title": "Book Club Meeting",
            "content": "Monthly book club meeting to discuss 'The Alchemist'. Coffee and snacks provided!",
            "author_id": users[1].id,
            "area_id": areas[1].id,
            "event_date": datetime.now() + timedelta(days=5),
            "max_participants": 15
        },
        {
            "title": "Lost Cat - Please Help",
            "content": "My cat Whiskers went missing yesterday evening. Orange tabby with white paws. Please contact if seen.",
            "author_id": users[2].id,
            "area_id": areas[0].id
        },
        {
            "title": "Yoga Classes Starting",
            "content": "Starting beginner-friendly yoga classes every Tuesday and Thursday evening. Join for better health!",
            "author_id": users[0].id,
            "area_id": areas[2].id,
            "event_date": datetime.now() + timedelta(days=1),
            "max_participants": 20
        }
    ]
    
    for post_data in posts_data:
        post = Post(**post_data)
        db.add(post)
    
    db.commit()
    print(f"Added {len(posts_data)} posts")

def main():
    print("Seeding database with sample data...")
    seed_areas()
    seed_users()
    seed_posts()
    print("Database seeding completed!")

if __name__ == "__main__":
    main()