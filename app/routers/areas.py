from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from ..database import get_db
from ..models import Area
from ..schemas import Area as AreaSchema

router = APIRouter()

@router.get("/near", response_model=list[AreaSchema], tags=["Areas"])
async def get_nearby_areas(
    lat: float = Query(..., description="Latitude"),
    lng: float = Query(..., description="Longitude"),
    radius: float = Query(1000, description="Search radius in meters"),
    db: Session = Depends(get_db)
):
    # Calculate distance using Haversine formula (simplified)
    # For production, consider using PostGIS or similar
    areas = db.query(Area).all()
    
    nearby_areas = []
    for area in areas:
        # Simple distance calculation (not accurate for large distances)
        distance = ((area.latitude - lat) ** 2 + (area.longitude - lng) ** 2) ** 0.5 * 111000  # Rough conversion to meters
        if distance <= radius:
            nearby_areas.append(area)
    
    return nearby_areas