from pydantic import BaseModel, Field
from typing import List, Dict, Any

class ActiveUsersPoint(BaseModel):
    date: str = Field(..., description="Date or iso-week string")
    count: int = Field(..., description="Unique active guest users count")

class ActiveUsersResponse(BaseModel):
    metric: str = Field(..., description="Identifier (e.g., DAU or WAU)")
    data: List[ActiveUsersPoint] = Field(..., description="Timeline chart data points")

class QuestionsMetricResponse(BaseModel):
    served: int = Field(..., description="Total questions loaded to clients")
    answered: int = Field(..., description="Total questions with submitted answers")

class AvgResponseTimeResponse(BaseModel):
    average_duration_sec: float = Field(..., description="Overall mean response delay")

class CompletionRateResponse(BaseModel):
    started_sessions: int = Field(..., description="Total quizzes initialized")
    completed_sessions: int = Field(..., description="Quizzes finished by guest users")
    completion_rate_percent: float = Field(..., description="Percentage of starting sessions that finished")

class PeakHourPoint(BaseModel):
    hour: int = Field(..., description="Hour of day (0-23)")
    event_count: int = Field(..., description="Total analytics transactions registered in this hour")

class PeakHoursResponse(BaseModel):
    data: List[PeakHourPoint] = Field(..., description="Hourly frequency distribution")

class DropoffFunnelPoint(BaseModel):
    stage: str = Field(..., description="Stage name (e.g. 'Started', 'Q1 Answered', 'Q2 Answered'...)")
    count: int = Field(..., description="Users who completed this stage")
    dropoff_count: int = Field(..., description="Users who abandoned at this exact stage")
    dropoff_rate: float = Field(..., description="Percentage of drop-off at this stage")

class DropoffResponse(BaseModel):
    funnel: List[DropoffFunnelPoint] = Field(..., description="Funnel stages representation")
