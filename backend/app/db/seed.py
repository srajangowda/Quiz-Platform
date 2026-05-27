import asyncio
import random
from datetime import datetime, timedelta
import uuid
from faker import Faker
from motor.motor_asyncio import AsyncIOMotorDatabase
import logging

logger = logging.getLogger(__name__)
fake = Faker()

# Predefined high-quality MCQ structures for our seed script
MCQ_TEMPLATES = [
    {
        "question": "What is the primary coordinate representing displacement per unit of time in a specified direction?",
        "options": ["Speed", "Velocity", "Distance", "Acceleration"],
        "correct_answer": 1
    },
    {
        "question": "If a particle covers half a revolution on a circular path of radius R, what is the ratio of distance to displacement?",
        "options": ["π / 2", "2 / π", "π", "Zero"],
        "correct_answer": 0
    },
    {
        "question": "Which of the following describes Newton's first law of motion?",
        "options": ["Action equals reaction", "Force equals mass times acceleration", "Law of Inertia", "Gravitational constant"],
        "correct_answer": 2
    },
    {
        "question": "In an elastic collision, which physical properties are conserved?",
        "options": ["Only kinetic energy", "Only momentum", "Both momentum and kinetic energy", "Neither momentum nor kinetic energy"],
        "correct_answer": 2
    },
    {
        "question": "What is the escape velocity of an object from Earth's surface approximately?",
        "options": ["9.8 km/s", "11.2 km/s", "42.1 km/s", "1.5 km/s"],
        "correct_answer": 1
    },
    {
        "question": "Which constant represents the ratio of stress to strain in the elastic limit?",
        "options": ["Young's Modulus", "Poisson's Ratio", "Bulk Modulus", "Shear Modulus"],
        "correct_answer": 0
    },
    {
        "question": "What happens to the pressure of a gas if its volume is halved at a constant temperature?",
        "options": ["Remains unchanged", "Halved", "Doubled", "Quadrupled"],
        "correct_answer": 2
    },
    {
        "question": "Which type of wave does not require any material medium for propagation?",
        "options": ["Sound waves", "Water waves", "Seismic waves", "Electromagnetic waves"],
        "correct_answer": 3
    }
]

# Quick helper to generate a question on the fly
def make_question(chapter_id, index):
    template = MCQ_TEMPLATES[index % len(MCQ_TEMPLATES)]
    # Tweak slightly so it looks unique per chapter
    question_text = f"[{chapter_id[:6].upper()}-Q{index+1}] {template['question']}"
    return {
        "_id": f"q_{chapter_id}_{index+1}",
        "chapter_id": chapter_id,
        "question": question_text,
        "options": template["options"],
        "correct_answer": template["correct_answer"]
    }

async def seed_database_direct(db: AsyncIOMotorDatabase) -> dict:
    """Core seeding logic. Clears all existing collections and inserts premium fresh data."""
    # 1. Clear existing collections
    collections_to_clear = [
        "exams", "subjects", "chapters", "questions",
        "quiz_sessions", "responses", "analytics_events"
    ]
    for col in collections_to_clear:
        await db[col].delete_many({})
    logger.info("Cleared all existing database collections.")

    # 2. Insert Exams
    exams_data = [
        {
            "_id": "exam_science",
            "name": "Science & Engineering",
            "description": "Preparation for engineering entrance and physics olympiads.",
            "icon": "Atom"
        },
        {
            "_id": "exam_humanities",
            "name": "Humanities & GK",
            "description": "History, Geography, Civics and competitive exams.",
            "icon": "Globe"
        },
        {
            "_id": "exam_commerce",
            "name": "Commerce & Economics",
            "description": "Financial accounting, macroeconomics, and statistics.",
            "icon": "TrendingUp"
        }
    ]
    await db.exams.insert_many(exams_data)

    # 3. Insert Subjects
    subjects_data = [
        # Science & Engineering
        {"_id": "subj_physics", "exam_id": "exam_science", "name": "Physics", "description": "Kinematics, Mechanics, and Thermodynamics"},
        {"_id": "subj_chemistry", "exam_id": "exam_science", "name": "Chemistry", "description": "Organic, Inorganic, and Physical Chemistry"},
        {"_id": "subj_maths", "exam_id": "exam_science", "name": "Mathematics", "description": "Calculus, Algebra, and Probability"},
        # Humanities & GK
        {"_id": "subj_history", "exam_id": "exam_humanities", "name": "History", "description": "Ancient civilizations, modern revolutions, and world wars"},
        {"_id": "subj_geography", "exam_id": "exam_humanities", "name": "Geography", "description": "Climatology, topography, and spatial distributions"},
        {"_id": "subj_civics", "exam_id": "exam_humanities", "name": "Civics & Polity", "description": "Constitutions, government bodies, and human rights"},
        # Commerce
        {"_id": "subj_economics", "exam_id": "exam_commerce", "name": "Economics", "description": "Microeconomics and global trade models"},
        {"_id": "subj_accounting", "exam_id": "exam_commerce", "name": "Accounting", "description": "Double entry bookkeeping, ledger, and balance sheets"},
        {"_id": "subj_finance", "exam_id": "exam_commerce", "name": "Finance", "description": "Corporate finance and risk valuation theories"},
        {"_id": "subj_marketing", "exam_id": "exam_commerce", "name": "Business Marketing", "description": "Consumer psychology and brand growth strategies"}
    ]
    await db.subjects.insert_many(subjects_data)

    # 4. Insert Chapters (3 chapters per subject = 30 chapters total)
    chapters_data = []
    subject_chapter_map = {
        "subj_physics": [("chap_kinematics", "Kinematics & Vectors"), ("chap_laws_motion", "Laws of Motion"), ("chap_thermo", "Thermodynamics")],
        "subj_chemistry": [("chap_atomic_structure", "Atomic Structure"), ("chap_periodic_table", "Periodic Classification"), ("chap_organic_basics", "Organic Chemistry Basics")],
        "subj_maths": [("chap_calculus", "Differential Calculus"), ("chap_vectors", "Vector Algebra"), ("chap_probability", "Probability Distributions")],
        "subj_history": [("chap_ancient_egypt", "Ancient Egyptian Empire"), ("chap_french_rev", "The French Revolution"), ("chap_ww2", "World War II Dynamics")],
        "subj_geography": [("chap_earth_crust", "Earth Crust & Tectonics"), ("chap_atmosphere", "Atmospheric Layers"), ("chap_oceanography", "Ocean Currents & Tides")],
        "subj_civics": [("chap_constitution", "Constitutional Pillars"), ("chap_judiciary", "The Judicial Hierarchy"), ("chap_global_bodies", "United Nations & Global Bodies")],
        "subj_economics": [("chap_demand_supply", "Demand & Supply Mechanics"), ("chap_inflation", "Inflation & GDP Metrics"), ("chap_monetary_policy", "Central Banking Control")],
        "subj_accounting": [("chap_journal_entry", "Journal Ledger Entries"), ("chap_depreciation", "Asset Depreciation Models"), ("chap_trial_balance", "Trial Balance Preparation")],
        "subj_finance": [("chap_time_value", "Time Value of Money"), ("chap_capital_budget", "Capital Budgeting Rules"), ("chap_risk_return", "Risk & Return Tradeoffs")],
        "subj_marketing": [("chap_4ps_marketing", "The 4 Ps of Marketing"), ("chap_market_segment", "Market Segmentation"), ("chap_digital_branding", "Social Media Branding")]
    }

    for subject_id, list_chaps in subject_chapter_map.items():
        for chap_id, chap_name in list_chaps:
            chapters_data.append({
                "_id": chap_id,
                "subject_id": subject_id,
                "name": chap_name,
                "description": f"Core concepts and assessment questions for {chap_name}."
            })
    await db.chapters.insert_many(chapters_data)

    # 5. Insert Questions (roughly 7 questions per chapter * 30 chapters = 210 questions)
    questions_data = []
    for chap in chapters_data:
        # Generate 7 questions for this chapter
        for q_idx in range(7):
            questions_data.append(make_question(chap["_id"], q_idx))
    await db.questions.insert_many(questions_data)
    logger.info(f"Seeded {len(exams_data)} exams, {len(subjects_data)} subjects, {len(chapters_data)} chapters, and {len(questions_data)} questions.")

    # 6. Generate 14 days of realistic analytics events
    guest_ids = [f"gst_{uuid.uuid4().hex[:8]}" for _ in range(70)]
    now = datetime.utcnow()
    
    total_sessions_count = 0
    total_responses_count = 0
    total_events_count = 0
    
    sessions_to_insert = []
    responses_to_insert = []
    events_to_insert = []

    # Map question records by chapter for instant lookup during simulation
    chapter_questions = {}
    for q in questions_data:
        chap_id = q["chapter_id"]
        if chap_id not in chapter_questions:
            chapter_questions[chap_id] = []
        chapter_questions[chap_id].append(q)

    # Simulate sessions spread across the last 14 days
    for day_offset in range(14, -1, -1):
        day_date = now - timedelta(days=day_offset)
        
        # Select active guests for today (random subset of 70 guests)
        daily_active_guests = random.sample(guest_ids, random.randint(15, 30))
        
        for guest in daily_active_guests:
            # Each active guest can start 1 to 3 quiz sessions today
            quizzes_today = random.randint(1, 2)
            for _ in range(quizzes_today):
                # Pick a random chapter
                target_chap = random.choice(chapters_data)
                chap_id = target_chap["_id"]
                chap_qs = chapter_questions[chap_id]
                
                # Pick a random hour of the day (simulate peak times: more sessions at 14:00 - 16:00 and 19:00 - 22:00)
                hour_pool = [8, 9, 10, 11, 12, 13, 14, 14, 15, 15, 16, 16, 17, 18, 19, 19, 20, 20, 20, 21, 21, 22, 23]
                hour = random.choice(hour_pool)
                minute = random.randint(0, 59)
                second = random.randint(0, 59)
                
                session_start_time = day_date.replace(hour=hour, minute=minute, second=second)
                
                # Session status: 75% complete, 25% abandoned
                is_completed = random.random() < 0.75
                status_str = "completed" if is_completed else "abandoned"
                
                session_id = f"sess_{uuid.uuid4().hex[:12]}"
                
                # Create session row
                sessions_to_insert.append({
                    "_id": session_id,
                    "guest_id": guest,
                    "chapter_id": chap_id,
                    "status": status_str,
                    "started_at": session_start_time,
                    "completed_at": None if not is_completed else (session_start_time + timedelta(seconds=len(chap_qs) * 15)),
                    "total_questions": len(chap_qs)
                })
                total_sessions_count += 1
                
                # event: quiz_started
                events_to_insert.append({
                    "_id": f"evt_{uuid.uuid4().hex[:12]}",
                    "guest_id": guest,
                    "session_id": session_id,
                    "event_type": "quiz_started",
                    "timestamp": session_start_time,
                    "metadata": {"chapter_id": chap_id, "total_questions": len(chap_qs)}
                })
                total_events_count += 1
                
                # Answer questions
                # If completed, user answers all questions. If abandoned, they exit halfway (e.g. at question 3)
                num_to_answer = len(chap_qs) if is_completed else random.randint(1, len(chap_qs) - 2)
                
                current_time = session_start_time
                for q_idx in range(num_to_answer):
                    q = chap_qs[q_idx]
                    
                    # 1. Event: question_shown
                    shown_time = current_time + timedelta(seconds=random.randint(1, 3))
                    events_to_insert.append({
                        "_id": f"evt_{uuid.uuid4().hex[:12]}",
                        "guest_id": guest,
                        "session_id": session_id,
                        "event_type": "question_shown",
                        "timestamp": shown_time,
                        "metadata": {"question_id": q["_id"], "question_index": q_idx}
                    })
                    total_events_count += 1
                    
                    # Response latency: 5 to 45 seconds (average 14)
                    latency = round(random.uniform(5.0, 35.0), 2)
                    answered_time = shown_time + timedelta(seconds=latency)
                    
                    # 72% accuracy level
                    is_correct_ans = random.random() < 0.72
                    selected_opt = q["correct_answer"] if is_correct_ans else (q["correct_answer"] + random.randint(1, 3)) % 4
                    
                    # Store response
                    responses_to_insert.append({
                        "_id": f"resp_{uuid.uuid4().hex[:12]}",
                        "session_id": session_id,
                        "question_id": q["_id"],
                        "question_shown_at": shown_time,
                        "answered_at": answered_time,
                        "response_duration_sec": latency,
                        "selected_option": selected_opt,
                        "is_correct": is_correct_ans
                    })
                    total_responses_count += 1
                    
                    # 2. Event: question_answered
                    events_to_insert.append({
                        "_id": f"evt_{uuid.uuid4().hex[:12]}",
                        "guest_id": guest,
                        "session_id": session_id,
                        "event_type": "question_answered",
                        "timestamp": answered_time,
                        "metadata": {
                            "question_id": q["_id"],
                            "response_duration_sec": latency,
                            "is_correct": is_correct_ans
                        }
                    })
                    total_events_count += 1
                    
                    # Tick time forward
                    current_time = answered_time + timedelta(seconds=random.randint(2, 6))
                
                # If completed, add completion metadata and event
                if is_completed:
                    events_to_insert.append({
                        "_id": f"evt_{uuid.uuid4().hex[:12]}",
                        "guest_id": guest,
                        "session_id": session_id,
                        "event_type": "quiz_completed",
                        "timestamp": current_time,
                        "metadata": {"chapter_id": chap_id}
                    })
                    total_events_count += 1
                    
                    # Sync completion time on session record
                    sessions_to_insert[-1]["completed_at"] = current_time
                else:
                    # If abandoned, log an exit event
                    events_to_insert.append({
                        "_id": f"evt_{uuid.uuid4().hex[:12]}",
                        "guest_id": guest,
                        "session_id": session_id,
                        "event_type": "quiz_abandoned",
                        "timestamp": current_time,
                        "metadata": {"chapter_id": chap_id, "questions_answered": num_to_answer}
                    })
                    total_events_count += 1

    # Insert simulated historical transactions in batches for high speed
    if sessions_to_insert:
        await db.quiz_sessions.insert_many(sessions_to_insert)
    if responses_to_insert:
        await db.responses.insert_many(responses_to_insert)
    if events_to_insert:
        await db.analytics_events.insert_many(events_to_insert)
        
    logger.info(f"Historical simulation complete: Generated {total_sessions_count} sessions, {total_responses_count} answers, and {total_events_count} events.")
    
    return {
        "exams": len(exams_data),
        "subjects": len(subjects_data),
        "chapters": len(chapters_data),
        "questions": len(questions_data),
        "sessions": total_sessions_count,
        "responses": total_responses_count,
        "events": total_events_count
    }

async def main():
    """CLI support runner."""
    from motor.motor_asyncio import AsyncIOMotorClient
    from app.config import settings
    
    logger.info("Initializing database client...")
    client = AsyncIOMotorClient(settings.MONGODB_URL)
    db = client[settings.DATABASE_NAME]
    
    summary = await seed_database_direct(db)
    logger.info(f"Database successfully seeded! Summary: {summary}")
    client.close()

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
