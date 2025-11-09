from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..auth import get_current_user
from ..models import User, UserLocation
from ..schemas import User as UserSchema, UserUpdate, UserLocationCreate, UserLocation as UserLocationSchema

router = APIRouter()

@router.get("/me", response_model=UserSchema, tags=["User Profile"])
async def get_current_user_profile(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return current_user

@router.put("/me", response_model=UserSchema, tags=["User Profile"])
async def update_user_profile(
    user_update: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    for field, value in user_update.dict(exclude_unset=True).items():
        setattr(current_user, field, value)
    db.commit()
    db.refresh(current_user)
    return current_user

@router.post("/me/location", response_model=UserLocationSchema, tags=["User Profile"])
async def add_user_location(
    location: UserLocationCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Remove existing location if any
    db.query(UserLocation).filter(UserLocation.user_id == current_user.id).delete()
    
    # Add new location
    db_location = UserLocation(
        user_id=current_user.id,
        latitude=location.latitude,
        longitude=location.longitude,
        address=location.address
    )
    db.add(db_location)
    db.commit()
    db.refresh(db_location)
    return db_location