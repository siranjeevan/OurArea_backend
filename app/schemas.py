from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# User schemas
class UserBase(BaseModel):
    email: str
    username: str
    name: str

class UserCreate(UserBase):
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class UserUpdate(BaseModel):
    name: Optional[str] = None
    avatar: Optional[str] = None
    bio: Optional[str] = None

class UserLocationBase(BaseModel):
    latitude: float
    longitude: float
    address: Optional[str] = None

class UserLocationCreate(UserLocationBase):
    pass

class UserLocation(UserLocationBase):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class User(UserBase):
    id: int
    avatar: Optional[str] = None
    bio: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    locations: List[UserLocation] = []

    class Config:
        from_attributes = True

# Area schemas
class AreaBase(BaseModel):
    name: str
    latitude: float
    longitude: float
    radius: float

class AreaCreate(AreaBase):
    pass

class Area(AreaBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Post schemas
class PostBase(BaseModel):
    title: str
    content: str
    image_url: Optional[str] = None
    area_id: int
    event_date: Optional[datetime] = None
    max_participants: Optional[int] = None

class PostCreate(PostBase):
    pass

class PostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    image_url: Optional[str] = None
    event_date: Optional[datetime] = None
    max_participants: Optional[int] = None

class CommentBase(BaseModel):
    content: str

class CommentCreate(CommentBase):
    pass

class Comment(CommentBase):
    id: int
    post_id: int
    author_id: int
    created_at: datetime
    author: User

    class Config:
        from_attributes = True

class Post(PostBase):
    id: int
    author_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    author: User
    area: Area
    comments: List[Comment] = []
    likes_count: int = 0
    wishlists_count: int = 0
    joins_count: int = 0

    class Config:
        from_attributes = True

# Report schemas
class ReportBase(BaseModel):
    reason: str
    description: Optional[str] = None

class ReportCreate(ReportBase):
    post_id: Optional[int] = None
    user_id: Optional[int] = None

class Report(ReportBase):
    id: int
    reporter_id: int
    post_id: Optional[int] = None
    user_id: Optional[int] = None
    created_at: datetime

    class Config:
        from_attributes = True

# Token schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None