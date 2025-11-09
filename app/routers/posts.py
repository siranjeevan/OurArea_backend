from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import desc
from typing import List
from ..database import get_db
from ..auth import get_current_user
from ..models import Post, Comment, User, Area, post_likes, post_wishlists, post_joins
from ..schemas import Post as PostSchema, PostCreate, PostUpdate, Comment as CommentSchema, CommentCreate

router = APIRouter()

def get_post_with_counts(db: Session, post_id: int):
    post = db.query(Post).options(
        joinedload(Post.author),
        joinedload(Post.area),
        joinedload(Post.comments).joinedload(Comment.author)
    ).filter(Post.id == post_id).first()
    
    if post:
        post.likes_count = db.query(post_likes).filter(post_likes.c.post_id == post_id).count()
        post.wishlists_count = db.query(post_wishlists).filter(post_wishlists.c.post_id == post_id).count()
        post.joins_count = db.query(post_joins).filter(post_joins.c.post_id == post_id).count()
    
    return post

@router.get("/", response_model=List[PostSchema], tags=["Posts - Feed"])
async def get_feed(
    area_id: int = Query(..., description="Area ID to filter posts"),
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    posts = db.query(Post).options(
        joinedload(Post.author),
        joinedload(Post.area),
        joinedload(Post.comments).joinedload(Comment.author)
    ).filter(Post.area_id == area_id).order_by(desc(Post.created_at)).offset(skip).limit(limit).all()
    
    for post in posts:
        post.likes_count = db.query(post_likes).filter(post_likes.c.post_id == post.id).count()
        post.wishlists_count = db.query(post_wishlists).filter(post_wishlists.c.post_id == post.id).count()
        post.joins_count = db.query(post_joins).filter(post_joins.c.post_id == post.id).count()
    
    return posts

@router.post("/", response_model=PostSchema, tags=["Posts - Feed"])
async def create_post(
    post: PostCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Verify area exists
    area = db.query(Area).filter(Area.id == post.area_id).first()
    if not area:
        raise HTTPException(status_code=404, detail="Area not found")
    
    db_post = Post(
        title=post.title,
        content=post.content,
        image_url=post.image_url,
        author_id=current_user.id,
        area_id=post.area_id,
        event_date=post.event_date,
        max_participants=post.max_participants
    )
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    
    return get_post_with_counts(db, db_post.id)

@router.get("/{post_id}", response_model=PostSchema, tags=["Posts - Management"])
async def get_post(post_id: int, db: Session = Depends(get_db)):
    post = get_post_with_counts(db, post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post

@router.put("/{post_id}", response_model=PostSchema, tags=["Posts - Management"])
async def update_post(
    post_id: int,
    post_update: PostUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    if post.author_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this post")
    
    for field, value in post_update.dict(exclude_unset=True).items():
        setattr(post, field, value)
    
    db.commit()
    db.refresh(post)
    return get_post_with_counts(db, post_id)

@router.delete("/{post_id}", tags=["Posts - Management"])
async def delete_post(
    post_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    if post.author_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this post")
    
    db.delete(post)
    db.commit()
    return {"message": "Post deleted"}

@router.post("/{post_id}/like", tags=["Posts - Interactions"])
async def toggle_like(
    post_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    # Check if user already liked
    existing_like = db.query(post_likes).filter(
        post_likes.c.user_id == current_user.id,
        post_likes.c.post_id == post_id
    ).first()
    
    if existing_like:
        # Unlike
        db.execute(post_likes.delete().where(
            post_likes.c.user_id == current_user.id,
            post_likes.c.post_id == post_id
        ))
        action = "unliked"
    else:
        # Like
        db.execute(post_likes.insert().values(
            user_id=current_user.id,
            post_id=post_id
        ))
        action = "liked"
    
    db.commit()
    return {"message": f"Post {action}"}

@router.post("/{post_id}/wishlist", tags=["Posts - Interactions"])
async def toggle_wishlist(
    post_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    # Check if user already wishlisted
    existing_wishlist = db.query(post_wishlists).filter(
        post_wishlists.c.user_id == current_user.id,
        post_wishlists.c.post_id == post_id
    ).first()
    
    if existing_wishlist:
        # Remove from wishlist
        db.execute(post_wishlists.delete().where(
            post_wishlists.c.user_id == current_user.id,
            post_wishlists.c.post_id == post_id
        ))
        action = "removed from wishlist"
    else:
        # Add to wishlist
        db.execute(post_wishlists.insert().values(
            user_id=current_user.id,
            post_id=post_id
        ))
        action = "added to wishlist"
    
    db.commit()
    return {"message": f"Post {action}"}

@router.post("/{post_id}/join", tags=["Posts - Interactions"])
async def toggle_join(
    post_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    # Check if user already joined
    existing_join = db.query(post_joins).filter(
        post_joins.c.user_id == current_user.id,
        post_joins.c.post_id == post_id
    ).first()
    
    if existing_join:
        # Leave
        db.execute(post_joins.delete().where(
            post_joins.c.user_id == current_user.id,
            post_joins.c.post_id == post_id
        ))
        action = "left"
    else:
        # Join
        db.execute(post_joins.insert().values(
            user_id=current_user.id,
            post_id=post_id
        ))
        action = "joined"
    
    db.commit()
    return {"message": f"Event {action}"}

@router.get("/{post_id}/comments", response_model=List[CommentSchema], tags=["Posts - Comments"])
async def get_comments(post_id: int, db: Session = Depends(get_db)):
    comments = db.query(Comment).options(joinedload(Comment.author)).filter(Comment.post_id == post_id).all()
    return comments

@router.post("/{post_id}/comments", response_model=CommentSchema, tags=["Posts - Comments"])
async def add_comment(
    post_id: int,
    comment: CommentCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    db_comment = Comment(
        content=comment.content,
        post_id=post_id,
        author_id=current_user.id
    )
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    
    # Load author for response
    db_comment.author = current_user
    return db_comment