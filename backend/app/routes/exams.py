from fastapi import APIRouter, Depends
from typing import List
from app.db.mongodb import get_database
from app.schemas.quiz import ExamResponse
from motor.motor_asyncio import AsyncIOMotorDatabase

router = APIRouter()

@router.get("/", response_model=List[ExamResponse])
async def get_all_exams(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Fetch all available exams from the database."""
    exams = await db.exams.find().to_list(length=100)
    # Map MongoDB '_id' field to 'id' for frontend readability
    return [{"id": e["_id"], **{k: v for k, v in e.items() if k != "_id"}} for e in exams]
