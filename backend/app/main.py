from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import logging

from app.config import settings
from app.db.mongodb import connect_to_mongo, close_mongo_connection, get_database
from app.routes import exams, subjects, chapters, quiz, analytics
from motor.motor_asyncio import AsyncIOMotorDatabase

# Configure Logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifecycle manager that triggers database connections and releases them on shutdown."""
    await connect_to_mongo()
    yield
    await close_mongo_connection()

# Initialize FastAPI App
app = FastAPI(
    title=settings.PROJECT_NAME,
    version="1.0.0",
    lifespan=lifespan,
    debug=settings.DEBUG
)

# Configure CORS Middleware
# Allows React Vite app (usually port 5173 or 3000) to communicate with API securely
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, lock this down to Vercel/domain endpoints
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Router Modules
app.include_router(exams.router, prefix="/exams", tags=["Exams"])
app.include_router(subjects.router, prefix="/subjects", tags=["Subjects"])
app.include_router(chapters.router, prefix="/chapters", tags=["Chapters"])
app.include_router(quiz.router, prefix="/quiz", tags=["Quiz Core"])
app.include_router(analytics.router, prefix="/analytics", tags=["Analytics Operations"])

@app.get("/")
async def api_root():
    """Simple API index route showing connection health status."""
    return {
        "status": "healthy",
        "project": settings.PROJECT_NAME,
        "version": "1.0.0",
        "docs_url": "/docs"
    }

@app.post("/db/seed", tags=["Database Maintenance"])
async def trigger_seeding(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Developer helper endpoint to dynamically re-seed the MongoDB Atlas instance with mock data."""
    try:
        from app.db.seed import seed_database_direct
        logger.info("Dynamic database seed triggered via endpoint.")
        summary = await seed_database_direct(db)
        return {
            "status": "success",
            "message": "Database seeded successfully with fake analytical records.",
            "summary": summary
        }
    except Exception as e:
        logger.error(f"Error seeding database: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to seed database: {str(e)}"
        )
