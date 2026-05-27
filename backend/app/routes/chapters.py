from fastapi import APIRouter, Depends
from typing import List
from app.db.mongodb import get_database
from app.schemas.quiz import ChapterResponse
from motor.motor_asyncio import AsyncIOMotorDatabase

router = APIRouter()

@router.get("/{subject_id}", response_model=List[ChapterResponse])
async def get_chapters_by_subject(subject_id: str, db: AsyncIOMotorDatabase = Depends(get_database)):
    """Fetch all chapters linked to a parent subject ID."""
    chapters = await db.chapters.find({"subject_id": subject_id}).to_list(length=100)
    # Map MongoDB '_id' field to 'id' for frontend readability
    return [{"id": c["_id"], **{k: v for k, v in c.items() if k != "_id"}} for c in chapters]
