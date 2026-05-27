from fastapi import APIRouter, Depends
from typing import List
from app.db.mongodb import get_database
from app.schemas.quiz import SubjectResponse
from motor.motor_asyncio import AsyncIOMotorDatabase

router = APIRouter()

@router.get("/{exam_id}", response_model=List[SubjectResponse])
async def get_subjects_by_exam(exam_id: str, db: AsyncIOMotorDatabase = Depends(get_database)):
    """Fetch all subjects linked to a parent exam ID."""
    subjects = await db.subjects.find({"exam_id": exam_id}).to_list(length=100)
    # Map MongoDB '_id' field to 'id' for frontend readability
    return [{"id": s["_id"], **{k: v for k, v in s.items() if k != "_id"}} for s in subjects]
