from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..auth import get_current_user
from ..models import Report, Post, User
from ..schemas import ReportCreate, Report as ReportSchema

router = APIRouter()

@router.post("/", response_model=ReportSchema, tags=["Reports"])
async def create_report(
    report: ReportCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Validate that either post_id or user_id is provided, but not both
    if not report.post_id and not report.user_id:
        raise HTTPException(status_code=400, detail="Either post_id or user_id must be provided")
    if report.post_id and report.user_id:
        raise HTTPException(status_code=400, detail="Cannot report both post and user in single report")
    
    # Validate post exists if post_id provided
    if report.post_id:
        post = db.query(Post).filter(Post.id == report.post_id).first()
        if not post:
            raise HTTPException(status_code=404, detail="Post not found")
    
    # Validate user exists if user_id provided
    if report.user_id:
        reported_user = db.query(User).filter(User.id == report.user_id).first()
        if not reported_user:
            raise HTTPException(status_code=404, detail="User not found")
        if reported_user.id == current_user.id:
            raise HTTPException(status_code=400, detail="Cannot report yourself")
    
    db_report = Report(
        reporter_id=current_user.id,
        post_id=report.post_id,
        user_id=report.user_id,
        reason=report.reason,
        description=report.description
    )
    db.add(db_report)
    db.commit()
    db.refresh(db_report)
    return db_report