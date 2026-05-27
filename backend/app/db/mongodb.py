import logging
from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings

logger = logging.getLogger(__name__)

class Database:
    client: AsyncIOMotorClient = None
    db = None

db_instance = Database()

async def connect_to_mongo():
    """Establish connection to MongoDB Atlas or local instance."""
    logger.info(f"Connecting to MongoDB at {settings.MONGODB_URL.split('@')[-1] if '@' in settings.MONGODB_URL else settings.MONGODB_URL}...")
    try:
        db_instance.client = AsyncIOMotorClient(settings.MONGODB_URL)
        db_instance.db = db_instance.client[settings.DATABASE_NAME]
        
        # Quick ping test to verify Atlas credentials/connectivity
        await db_instance.client.admin.command('ping')
        logger.info("Successfully connected to MongoDB.")
        
        # Setup Database Indices for optimized aggregation pipelines
        await setup_indices()
    except Exception as e:
        logger.error(f"Failed to connect to MongoDB: {e}")
        raise e

async def close_mongo_connection():
    """Close MongoDB connection client."""
    if db_instance.client:
        db_instance.client.close()
        logger.info("MongoDB connection closed.")

async def get_database():
    """Dependency to retrieve active database instance."""
    return db_instance.db

async def setup_indices():
    """Create essential indices to speed up calculations on DAU/WAU and peak hours aggregation pipelines."""
    if db_instance.db is not None:
        try:
            # Responses indices for fast queries inside quiz sessions
            await db_instance.db.responses.create_index([("session_id", 1)])
            await db_instance.db.responses.create_index([("question_id", 1)])
            
            # Analytics indices for DAU/WAU, peak hours calculations
            await db_instance.db.analytics_events.create_index([("timestamp", -1)])
            await db_instance.db.analytics_events.create_index([("guest_id", 1), ("timestamp", -1)])
            await db_instance.db.analytics_events.create_index([("event_type", 1)])
            
            # Quiz Sessions indices
            await db_instance.db.quiz_sessions.create_index([("guest_id", 1)])
            await db_instance.db.quiz_sessions.create_index([("chapter_id", 1)])
            await db_instance.db.quiz_sessions.create_index([("status", 1)])
            
            logger.info("Database indices verified/created successfully.")
        except Exception as e:
            logger.warning(f"Error creating database indices: {e}")
