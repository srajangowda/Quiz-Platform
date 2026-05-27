from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from datetime import datetime
import uuid
import logging

from app.db.mongodb import get_database
from app.schemas.quiz import (
    QuizStartRequest, QuizStartResponse,
    QuestionResponse,
    AnswerSubmitRequest, AnswerSubmitResponse,
    QuizCompleteRequest, QuizCompleteResponse
)
from motor.motor_asyncio import AsyncIOMotorDatabase

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/start", response_model=QuizStartResponse)
async def start_quiz(payload: QuizStartRequest, db: AsyncIOMotorDatabase = Depends(get_database)):
    """Initialize a brand-new quiz session for a guest user on a specific chapter."""
    chapter = await db.chapters.find_one({"_id": payload.chapter_id})
    if not chapter:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Chapter {payload.chapter_id} not found."
        )
        
    # Get total questions in this chapter
    questions_count = await db.questions.count_documents({"chapter_id": payload.chapter_id})
    if questions_count == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot start quiz: this chapter has no questions loaded yet."
        )
        
    # Generate unique Session ID
    session_id = f"sess_{uuid.uuid4().hex[:12]}"
    
    # Create Session Object
    session_doc = {
        "_id": session_id,
        "guest_id": payload.guest_id,
        "chapter_id": payload.chapter_id,
        "status": "started",
        "started_at": datetime.utcnow(),
        "completed_at": None,
        "total_questions": questions_count
    }
    
    # Store in Database
    await db.quiz_sessions.insert_one(session_doc)
    
    # Record Analytics Event: quiz_started
    event_doc = {
        "_id": f"evt_{uuid.uuid4().hex[:12]}",
        "guest_id": payload.guest_id,
        "session_id": session_id,
        "event_type": "quiz_started",
        "timestamp": datetime.utcnow(),
        "metadata": {
            "chapter_id": payload.chapter_id,
            "total_questions": questions_count
        }
    }
    await db.analytics_events.insert_one(event_doc)
    
    return {
        "session_id": session_id,
        "chapter_id": payload.chapter_id,
        "guest_id": payload.guest_id,
        "total_questions": questions_count
    }

@router.get("/{session_id}/questions", response_model=List[QuestionResponse])
async def get_quiz_questions(session_id: str, db: AsyncIOMotorDatabase = Depends(get_database)):
    """Fetch questions associated with this session. Crucial: correct_answer is excluded!"""
    session = await db.quiz_sessions.find_one({"_id": session_id})
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Quiz session {session_id} not found."
        )
        
    questions = await db.questions.find({"chapter_id": session["chapter_id"]}).to_list(length=100)
    
    # Track "question_shown" analytics event for all these questions
    events_to_insert = []
    now = datetime.utcnow()
    for index, q in enumerate(questions):
        events_to_insert.append({
            "_id": f"evt_{uuid.uuid4().hex[:12]}",
            "guest_id": session["guest_id"],
            "session_id": session_id,
            "event_type": "question_shown",
            "timestamp": now,
            "metadata": {
                "question_id": q["_id"],
                "question_index": index
            }
        })
        
    if events_to_insert:
        await db.analytics_events.insert_many(events_to_insert)
        
    # Map _id to id and exclude correct_answer field
    return [
        {
            "id": q["_id"],
            "chapter_id": q["chapter_id"],
            "question": q["question"],
            "options": q["options"]
        } for q in questions
    ]

@router.post("/answer", response_model=AnswerSubmitResponse)
async def submit_answer(payload: AnswerSubmitRequest, db: AsyncIOMotorDatabase = Depends(get_database)):
    """Log an answer submission, verify correctness, and record response duration."""
    session = await db.quiz_sessions.find_one({"_id": payload.session_id})
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Quiz session {payload.session_id} not found."
        )
        
    question = await db.questions.find_one({"_id": payload.question_id})
    if not question:
        raise HTTPException(
            status_code=status.HTTP_444_NOT_FOUND,
            detail=f"Question {payload.question_id} not found."
        )
        
    # Calculate response duration in seconds
    duration = (payload.answered_at - payload.question_shown_at).total_seconds()
    if duration < 0:
        duration = 0.0
        
    # Check correctness
    is_correct = payload.selected_option == question["correct_answer"]
    
    # Store Response
    response_id = f"resp_{uuid.uuid4().hex[:12]}"
    response_doc = {
        "_id": response_id,
        "session_id": payload.session_id,
        "question_id": payload.question_id,
        "question_shown_at": payload.question_shown_at,
        "answered_at": payload.answered_at,
        "response_duration_sec": round(duration, 2),
        "selected_option": payload.selected_option,
        "is_correct": is_correct
    }
    
    # Overwrite if response already exists (failsafe), else insert
    await db.responses.replace_one({"session_id": payload.session_id, "question_id": payload.question_id}, response_doc, upsert=True)
    
    # Record Analytics Event: question_answered
    event_doc = {
        "_id": f"evt_{uuid.uuid4().hex[:12]}",
        "guest_id": session["guest_id"],
        "session_id": payload.session_id,
        "event_type": "question_answered",
        "timestamp": datetime.utcnow(),
        "metadata": {
            "question_id": payload.question_id,
            "response_duration_sec": round(duration, 2),
            "is_correct": is_correct
        }
    }
    await db.analytics_events.insert_one(event_doc)
    
    return {
        "is_correct": is_correct,
        "correct_answer": question["correct_answer"],
        "response_duration_sec": round(duration, 2)
    }

@router.post("/complete", response_model=QuizCompleteResponse)
async def complete_quiz(payload: QuizCompleteRequest, db: AsyncIOMotorDatabase = Depends(get_database)):
    """Mark a quiz session as completed, aggregate performance stats, and log completion events."""
    session = await db.quiz_sessions.find_one({"_id": payload.session_id})
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Quiz session {payload.session_id} not found."
        )
        
    # Update Session status in DB
    await db.quiz_sessions.update_one(
        {"_id": payload.session_id},
        {
            "$set": {
                "status": "completed",
                "completed_at": datetime.utcnow()
            }
        }
    )
    
    # Record Analytics Event: quiz_completed
    event_doc = {
        "_id": f"evt_{uuid.uuid4().hex[:12]}",
        "guest_id": session["guest_id"],
        "session_id": payload.session_id,
        "event_type": "quiz_completed",
        "timestamp": datetime.utcnow(),
        "metadata": {
            "chapter_id": session["chapter_id"]
        }
    }
    await db.analytics_events.insert_one(event_doc)
    
    # Retrieve all user responses for this session to calculate summary statistics
    responses = await db.responses.find({"session_id": payload.session_id}).to_list(length=100)
    
    answered_questions = len(responses)
    correct_answers = sum(1 for r in responses if r["is_correct"])
    total_questions = session["total_questions"]
    
    score_percentage = round((correct_answers / total_questions) * 100, 1) if total_questions > 0 else 0.0
    
    # Average response speed
    avg_response_time = 0.0
    if answered_questions > 0:
        total_time = sum(r["response_duration_sec"] for r in responses)
        avg_response_time = round(total_time / answered_questions, 2)
        
    return {
        "session_id": payload.session_id,
        "total_questions": total_questions,
        "answered_questions": answered_questions,
        "correct_answers": correct_answers,
        "score_percentage": score_percentage,
        "avg_response_time_sec": avg_response_time
    }

@router.get("/{session_id}/review")
async def get_quiz_review(session_id: str, db: AsyncIOMotorDatabase = Depends(get_database)):
    """Fetch questions (with correct answers) and user responses for a completed session."""
    session = await db.quiz_sessions.find_one({"_id": session_id})
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Quiz session {session_id} not found."
        )
        
    # Fetch questions for this chapter
    questions = await db.questions.find({"chapter_id": session["chapter_id"]}).to_list(length=100)
    
    # Fetch user responses
    responses = await db.responses.find({"session_id": session_id}).to_list(length=100)
    
    # Serialize questions
    formatted_qs = [
        {
            "id": q["_id"],
            "chapter_id": q["chapter_id"],
            "question": q["question"],
            "options": q["options"],
            "correct_answer": q["correct_answer"]
        } for q in questions
      ]
      
    # Serialize responses
    formatted_resps = [
        {
            "id": r["_id"],
            "session_id": r["session_id"],
            "question_id": r["question_id"],
            "question_shown_at": r["question_shown_at"],
            "answered_at": r["answered_at"],
            "response_duration_sec": r["response_duration_sec"],
            "selected_option": r["selected_option"],
            "is_correct": r["is_correct"]
        } for r in responses
    ]
    
    return {
        "questions": formatted_qs,
        "responses": formatted_resps
    }

