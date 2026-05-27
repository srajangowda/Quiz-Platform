from fastapi import APIRouter, Depends
from app.db.mongodb import get_database
from app.services.analytics_service import AnalyticsService
from app.schemas.analytics import (
    ActiveUsersResponse,
    QuestionsMetricResponse,
    AvgResponseTimeResponse,
    CompletionRateResponse,
    PeakHoursResponse,
    DropoffResponse
)
from motor.motor_asyncio import AsyncIOMotorDatabase
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.get("/dau", response_model=ActiveUsersResponse)
async def get_dau(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Fetch Daily Active Users (DAU) timeline over the last 14 days."""
    data = await AnalyticsService.get_dau(db)
    return {"metric": "DAU", "data": data}

@router.get("/wau", response_model=ActiveUsersResponse)
async def get_wau(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Fetch Weekly Active Users (WAU) timeline over the last 8 weeks."""
    data = await AnalyticsService.get_wau(db)
    return {"metric": "WAU", "data": data}

@router.get("/questions-metrics", response_model=QuestionsMetricResponse)
async def get_questions_metrics(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Fetch counts for total questions served vs. total answered."""
    served = await AnalyticsService.get_questions_served(db)
    answered = await AnalyticsService.get_questions_answered(db)
    return {"served": served, "answered": answered}

@router.get("/avg-response-time", response_model=AvgResponseTimeResponse)
async def get_avg_response_time(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Fetch the average duration in seconds for submitting an option choice."""
    avg_time = await AnalyticsService.get_avg_response_time(db)
    return {"average_duration_sec": avg_time}

@router.get("/completion-rate", response_model=CompletionRateResponse)
async def get_completion_rate(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Fetch counts of total started sessions vs completed, and the rate."""
    result = await AnalyticsService.get_completion_rate(db)
    return result

@router.get("/peak-hours", response_model=PeakHoursResponse)
async def get_peak_hours(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Fetch hourly usage intensity mapping across a 24-hour cycle."""
    data = await AnalyticsService.get_peak_hours(db)
    return {"data": data}

@router.get("/dropoff", response_model=DropoffResponse)
async def get_dropoff_funnel(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Fetch step-by-step funnel dropoffs and stage completion levels."""
    data = await AnalyticsService.get_dropoff_funnel(db)
    return {"funnel": data}
