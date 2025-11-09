# Area Social API

A FastAPI-based social media platform for area-based communities.

## Features

- User authentication (signup/login)
- User profiles with location tracking
- Area-based posts and feeds
- Post interactions (like, wishlist, join events)
- Comments system
- Search functionality
- Reporting system

## API Endpoints

### Authentication
- `POST /auth/signup` - Register new user
- `POST /auth/login` - Login (returns token)

### Users
- `GET /users/me` - Get profile (includes location)
- `PUT /users/me` - Update name, avatar, bio, etc.
- `POST /users/me/location` - Add/update user location

### Areas
- `GET /areas/near` - Get nearest area (lat/lng)

### Posts
- `GET /feed` - Get posts by area (paginated)
- `POST /posts` - Create new post
- `GET /posts/{id}` - Get post detail
- `PUT /posts/{id}` - Update post
- `DELETE /posts/{id}` - Delete post
- `POST /posts/{id}/like` - Toggle like
- `POST /posts/{id}/wishlist` - Toggle wishlist
- `POST /posts/{id}/join` - RSVP join
- `GET /posts/{id}/comments` - Comments list
- `POST /posts/{id}/comments` - Add comment

### Search
- `GET /search` - Search posts

### Reports
- `POST /reports` - Report post/user

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set environment variables:
```bash
export DATABASE_URL="libsql://area-jeevith.aws-ap-south-1.turso.io"
```

3. Run database migrations:
```bash
alembic upgrade head
```

4. Start the server:
```bash
uvicorn main:app --reload
```

## Database

Uses libSQL (SQLite-compatible) with Turso for the database.

## Development

- API documentation available at `/docs` when running
- Uses JWT for authentication
- Pydantic for data validation
- SQLAlchemy for ORM