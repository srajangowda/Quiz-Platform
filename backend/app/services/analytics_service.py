from motor.motor_asyncio import AsyncIOMotorDatabase
from datetime import datetime, timedelta
from typing import List, Dict, Any
import logging

logger = logging.getLogger(__name__)

class AnalyticsService:
    @staticmethod
    async def get_dau(db: AsyncIOMotorDatabase) -> List[Dict[str, Any]]:
        """Calculate Daily Active Users (DAU) over the last 14 days."""
        # 14 days ago in ISO format
        start_date = datetime.utcnow() - timedelta(days=14)
        
        pipeline = [
            {
                "$match": {
                    "timestamp": {"$gte": start_date}
                }
            },
            {
                "$project": {
                    "date": {
                        "$dateToString": {
                            "format": "%Y-%m-%d",
                            "date": "$timestamp"
                        }
                    },
                    "guest_id": 1
                }
            },
            {
                "$group": {
                    "_id": "$date",
                    "unique_users": {"$addToSet": "$guest_id"}
                }
            },
            {
                "$project": {
                    "date": "$_id",
                    "count": {"$size": "$unique_users"},
                    "_id": 0
                }
            },
            {"$sort": {"date": 1}}
        ]
        
        cursor = db.analytics_events.aggregate(pipeline)
        results = await cursor.to_list(length=100)
        
        # Backfill any missing dates in the last 14 days with count=0 for a beautiful continuous line chart
        date_map = {r["date"]: r["count"] for r in results}
        continuous_data = []
        for i in range(14, -1, -1):
            d = (datetime.utcnow() - timedelta(days=i)).strftime("%Y-%m-%d")
            continuous_data.append({
                "date": d,
                "count": date_map.get(d, 0)
            })
            
        return continuous_data

    @staticmethod
    async def get_wau(db: AsyncIOMotorDatabase) -> List[Dict[str, Any]]:
        """Calculate Weekly Active Users (WAU) over the last 8 weeks."""
        start_date = datetime.utcnow() - timedelta(weeks=8)
        
        pipeline = [
            {
                "$match": {
                    "timestamp": {"$gte": start_date}
                }
            },
            {
                "$project": {
                    "week": {
                        "$concat": [
                            {"$dateToString": {"format": "%G-W", "date": "$timestamp"}},
                            {"$dateToString": {"format": "%V", "date": "$timestamp"}}
                        ]
                    },
                    "guest_id": 1
                }
            },
            {
                "$group": {
                    "_id": "$week",
                    "unique_users": {"$addToSet": "$guest_id"}
                }
            },
            {
                "$project": {
                    "date": "$_id",
                    "count": {"$size": "$unique_users"},
                    "_id": 0
                }
            },
            {"$sort": {"date": 1}}
        ]
        
        cursor = db.analytics_events.aggregate(pipeline)
        results = await cursor.to_list(length=50)
        
        # If there are empty results, seed a few weeks backfilled with zero to avoid empty charts
        if not results:
            for i in range(4, -1, -1):
                d = (datetime.utcnow() - timedelta(weeks=i))
                week_str = f"{d.strftime('%G')}-W{d.strftime('%V')}"
                results.append({"date": week_str, "count": 0})
        else:
            # Map for frontend compatibility
            for r in results:
                r["date"] = r.pop("date") if "date" in r else r.get("date", "")
        
        # Sort results by date format
        results = [{"date": r.get("date", r.get("_id", "")), "count": r["count"]} for r in results]
        results.sort(key=lambda x: x["date"])
        return results

    @staticmethod
    async def get_questions_served(db: AsyncIOMotorDatabase) -> int:
        """Count total questions served (shown to users)."""
        return await db.analytics_events.count_documents({"event_type": "question_shown"})

    @staticmethod
    async def get_questions_answered(db: AsyncIOMotorDatabase) -> int:
        """Count total questions answered successfully."""
        return await db.responses.count_documents({})

    @staticmethod
    async def get_avg_response_time(db: AsyncIOMotorDatabase) -> float:
        """Calculate the average response duration across all answered questions."""
        pipeline = [
            {
                "$group": {
                    "_id": None,
                    "avg_duration": {"$avg": "$response_duration_sec"}
                }
            }
        ]
        cursor = db.responses.aggregate(pipeline)
        results = await cursor.to_list(length=1)
        if results and results[0]["avg_duration"] is not None:
            return round(results[0]["avg_duration"], 2)
        return 0.0

    @staticmethod
    async def get_completion_rate(db: AsyncIOMotorDatabase) -> Dict[str, Any]:
        """Compute the quiz starting sessions vs completed sessions and rate percentage."""
        started = await db.quiz_sessions.count_documents({})
        completed = await db.quiz_sessions.count_documents({"status": "completed"})
        
        rate = round((completed / started) * 100, 1) if started > 0 else 0.0
        return {
            "started_sessions": started,
            "completed_sessions": completed,
            "completion_rate_percent": rate
        }

    @staticmethod
    async def get_peak_hours(db: AsyncIOMotorDatabase) -> List[Dict[str, Any]]:
        """Get activity distribution grouped by hour of the day (0-23)."""
        pipeline = [
            {
                "$project": {
                    "hour": {"$hour": "$timestamp"}
                }
            },
            {
                "$group": {
                    "_id": "$hour",
                    "event_count": {"$sum": 1}
                }
            },
            {
                "$project": {
                    "hour": "$_id",
                    "event_count": 1,
                    "_id": 0
                }
            },
            {"$sort": {"hour": 1}}
        ]
        
        cursor = db.analytics_events.aggregate(pipeline)
        results = await cursor.to_list(length=24)
        
        # Map indices to all 24 hours to ensure the graph looks uniform
        hour_map = {r["hour"]: r["event_count"] for r in results if r.get("hour") is not None}
        full_day_data = []
        for h in range(24):
            full_day_data.append({
                "hour": h,
                "event_count": hour_map.get(h, 0)
            })
            
        return full_day_data

    @staticmethod
    async def get_dropoff_funnel(db: AsyncIOMotorDatabase) -> List[Dict[str, Any]]:
        """Analyze funnel dropoffs from quiz session initialization through completed questions."""
        # 1. Total started sessions
        total_started = await db.quiz_sessions.count_documents({})
        if total_started == 0:
            return []
            
        # 2. Count answers per session
        pipeline = [
            {
                "$group": {
                    "_id": "$session_id",
                    "answers_count": {"$sum": 1}
                }
            }
        ]
        
        cursor = db.responses.aggregate(pipeline)
        session_answers = await cursor.to_list(length=10000)
        
        # Create bins of how many sessions reached each question index
        # We assume standard 10-question quizzes for drop-off analysis
        max_questions = 10
        stages = [0] * (max_questions + 1) # index 0 is started, 1 is Q1 answered, ..., 10 is Q10 answered
        
        # Started is total_started
        for s in session_answers:
            ans_count = min(s["answers_count"], max_questions)
            for step in range(1, ans_count + 1):
                stages[step] += 1
                
        # Total completed quizzes
        completed_count = await db.quiz_sessions.count_documents({"status": "completed"})
        
        funnel_data = []
        
        # Stage 0: Started
        current_users = total_started
        next_stage_users = stages[1]
        dropoff_count = current_users - next_stage_users
        dropoff_rate = round((dropoff_count / current_users) * 100, 1) if current_users > 0 else 0.0
        
        funnel_data.append({
            "stage": "Quiz Started",
            "count": current_users,
            "dropoff_count": dropoff_count,
            "dropoff_rate": dropoff_rate
        })
        
        # Stages 1 to 9: Answering questions
        for q in range(1, max_questions):
            current_users = stages[q]
            next_stage_users = stages[q+1] if q+1 <= max_questions else completed_count
            dropoff_count = current_users - next_stage_users
            dropoff_rate = round((dropoff_count / current_users) * 100, 1) if current_users > 0 else 0.0
            
            funnel_data.append({
                "stage": f"Q{q} Answered",
                "count": current_users,
                "dropoff_count": dropoff_count,
                "dropoff_rate": dropoff_rate
            })
            
        # Stage 10: Q10 Answered
        current_users = stages[max_questions]
        dropoff_count = current_users - completed_count
        dropoff_rate = round((dropoff_count / current_users) * 100, 1) if current_users > 0 else 0.0
        
        funnel_data.append({
            "stage": f"Q{max_questions} Answered",
            "count": current_users,
            "dropoff_count": dropoff_count,
            "dropoff_rate": dropoff_rate
        })
        
        # Final Stage: Completed
        funnel_data.append({
            "stage": "Quiz Completed",
            "count": completed_count,
            "dropoff_count": 0,
            "dropoff_rate": 0.0
        })
        
        return funnel_data
