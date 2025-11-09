from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import or_, desc
from typing import List
from ..database import get_db
from ..models import Post, Area, post_likes, post_wishlists, post_joins
from ..schemas import Post as PostSchema

router = APIRouter()

@router.get("/", response_model=List[PostSchema], tags=["Search"])
async def search_posts(
    q: str = Query(..., description="Search query"),
    area_id: int = Query(None, description="Area ID to filter results"),
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    query = db.query(Post).options(
        joinedload(Post.author),
        joinedload(Post.area)
    ).filter(
        or_(
            Post.title.contains(q),
            Post.content.contains(q)
        )
    )
    
    if area_id:
        query = query.filter(Post.area_id == area_id)
    
    posts = query.order_by(desc(Post.created_at)).offset(skip).limit(limit).all()
    
    for post in posts:
        post.likes_count = db.query(post_likes).filter(post_likes.c.post_id == post.id).count()
        post.wishlists_count = db.query(post_wishlists).filter(post_wishlists.c.post_id == post.id).count()
        post.joins_count = db.query(post_joins).filter(post_joins.c.post_id == post.id).count()
    
    return posts