from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

# ==========================================
# EXAMS
# ==========================================
class ExamBase(BaseModel):
    name: str = Field(..., description="Name of the exam (e.g., JEE Advanced)")
    description: str = Field(..., description="Details about the exam syllabus/structure")
    icon: str = Field(..., description="Lucide icon identifier (e.g., BookOpen, Atom)")

class ExamCreate(ExamBase):
    id: str = Field(..., alias="_id", description="Unique identifier for the exam")

class ExamResponse(ExamBase):
    id: str = Field(..., description="Unique string identifier")

# ==========================================
# SUBJECTS
# ==========================================
class SubjectBase(BaseModel):
    exam_id: str = Field(..., description="Foreign key reference to exams")
    name: str = Field(..., description="Name of the subject (e.g., Physics)")
    description: str = Field(..., description="A short summary of chapters covered")

class SubjectCreate(SubjectBase):
    id: str = Field(..., alias="_id", description="Unique identifier for the subject")

class SubjectResponse(SubjectBase):
    id: str = Field(..., description="Unique string identifier")

# ==========================================
# CHAPTERS
# ==========================================
class ChapterBase(BaseModel):
    subject_id: str = Field(..., description="Foreign key reference to subjects")
    name: str = Field(..., description="Name of the chapter")
    description: str = Field(..., description="Brief breakdown of core concepts")

class ChapterCreate(ChapterBase):
    id: str = Field(..., alias="_id", description="Unique identifier for the chapter")

class ChapterResponse(ChapterBase):
    id: str = Field(..., description="Unique string identifier")

# ==========================================
# QUESTIONS
# ==========================================
class QuestionBase(BaseModel):
    chapter_id: str = Field(..., description="Foreign key reference to chapters")
    question: str = Field(..., description="The multiple choice question text")
    options: List[str] = Field(..., description="List of four MCQ answers")

class QuestionCreate(QuestionBase):
    id: str = Field(..., alias="_id", description="Unique identifier for the question")
    correct_answer: int = Field(..., description="Index of correct answer (0-3)")

class QuestionResponse(QuestionBase):
    id: str = Field(..., description="Unique identifier")
    # Note: correct_answer is omitted here to prevent client-side cheating!

class QuestionFeedbackResponse(QuestionBase):
    id: str = Field(..., description="Unique identifier")
    correct_answer: int = Field(..., description="Index of correct answer (0-3)")

# ==========================================
# QUIZ SESSIONS
# ==========================================
class QuizStartRequest(BaseModel):
    chapter_id: str = Field(..., description="Chapter identifier to start quiz on")
    guest_id: str = Field(..., description="Anonymous, persistent user guest identifier")

class QuizStartResponse(BaseModel):
    session_id: str = Field(..., description="Unique active session identifier")
    chapter_id: str = Field(..., description="Chapter identifier started")
    guest_id: str = Field(..., description="Associated guest ID")
    total_questions: int = Field(..., description="Total questions loaded for session")

class AnswerSubmitRequest(BaseModel):
    session_id: str = Field(..., description="Active session ID")
    question_id: str = Field(..., description="Question being answered")
    selected_option: int = Field(..., description="Selected option index (0-3)")
    question_shown_at: datetime = Field(..., description="Timestamp when question was displayed to user")
    answered_at: datetime = Field(..., description="Timestamp when option was clicked")

class AnswerSubmitResponse(BaseModel):
    is_correct: bool = Field(..., description="Indicates if selection is correct")
    correct_answer: int = Field(..., description="Index of correct answer")
    response_duration_sec: float = Field(..., description="Response latency in seconds")

class QuizCompleteRequest(BaseModel):
    session_id: str = Field(..., description="Session ID being marked complete")

class QuizCompleteResponse(BaseModel):
    session_id: str = Field(..., description="Session ID completed")
    total_questions: int = Field(..., description="Total questions loaded")
    answered_questions: int = Field(..., description="Count of questions user submitted")
    correct_answers: int = Field(..., description="Correct count")
    score_percentage: float = Field(..., description="Accuracy score percent (0-100)")
    avg_response_time_sec: float = Field(..., description="Average response speed across quiz")
