from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.database import engine
from app.models import Base
from app.routers import auth, users, posts, areas, search, reports

# Create database tables
print("Creating database tables...")
try:
    Base.metadata.create_all(bind=engine)
    print("[SUCCESS] Database tables created successfully")
except Exception as e:
    print(f"[ERROR] Error creating tables: {e}")

app = FastAPI(title="Area Social API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://ourarea.vercel.app",
        "http://localhost:3000",
        "http://localhost:5173",
        "*"  # Remove in production
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global exception handler
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail},
    )

@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"},
    )

# Include routers without tags (tags will be set at route level)
app.include_router(auth.router, prefix="/auth")
app.include_router(users.router, prefix="/users")
app.include_router(posts.router, prefix="/posts")
app.include_router(areas.router, prefix="/areas")
app.include_router(search.router, prefix="/search")
app.include_router(reports.router, prefix="/reports")

@app.get("/")
async def root():
    return {"message": "Area Social API"}