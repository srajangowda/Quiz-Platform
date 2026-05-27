# 🚀 Quick Start Guide

## Prerequisites
- Python 3.10+
- Node.js 18+
- MongoDB (local installation)

## 🔧 Setup Instructions

### 1. Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # source venv/bin/activate  # Mac/Linux
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start MongoDB:**
   - Make sure MongoDB is installed and running on `mongodb://localhost:27017`
   - The `.env` file is already configured for local MongoDB

5. **Seed the database:**
   ```bash
   python -m app.db.seed
   ```

6. **Start the backend server:**
   ```bash
   python -m uvicorn app.main:app --reload --port 8000
   ```

   **OR use the provided script:**
   ```bash
   # From project root
   start_backend.bat
   ```

### 2. Frontend Setup

1. **Install dependencies:**
   ```bash
   npm install
   ```

2. **Start the development server:**
   ```bash
   npm run dev
   ```

3. **Open your browser:**
   - Frontend: http://localhost:5173
   - Backend API Docs: http://localhost:8000/docs

## 🧪 Testing the Application

### Automated Backend Testing
Run the test script to verify all endpoints:
```bash
python test_backend.py
```

### Manual Testing Flow
1. **Start with Exams:** Browse available exam categories
2. **Select Subject:** Choose a subject within an exam
3. **Pick Chapter:** Select a chapter to start quiz
4. **Take Quiz:** Answer questions one by one
5. **View Results:** See score and review answers
6. **Check Analytics:** View comprehensive analytics dashboard

## 📊 Features Implemented

### ✅ Core Requirements
- ✅ No login/signup (guest users)
- ✅ Multiple choice questions only
- ✅ Single correct answer per question
- ✅ No negative marking
- ✅ Questions shown one by one
- ✅ User answers and clicks Next
- ✅ Dummy data (exams, subjects, chapters, questions)
- ✅ Time tracking (question shown time, answer submitted time, response duration)

### ✅ Analytics Implemented
- ✅ Daily active users
- ✅ Weekly active users  
- ✅ Questions served
- ✅ Questions answered
- ✅ Average response time
- ✅ Quiz completion rate
- ✅ Peak activity hours
- ✅ Drop-off analysis

## 🗂️ Database Structure

### Collections Created:
- **exams** - Exam categories (Science, Humanities, Commerce)
- **subjects** - Subjects within each exam (Physics, Chemistry, etc.)
- **chapters** - Chapters within each subject
- **questions** - MCQ questions with options and correct answers
- **quiz_sessions** - User quiz sessions
- **responses** - User answers to questions
- **analytics_events** - Event tracking for analytics

### Sample Data Generated:
- 3 Exams
- 10 Subjects  
- 30 Chapters
- 210 Questions
- 14 days of historical user activity
- 500+ simulated quiz sessions
- 7,500+ question responses

## 🔍 API Endpoints

### Quiz Flow:
- `GET /exams` - List all exams
- `GET /subjects/{exam_id}` - Get subjects for exam
- `GET /chapters/{subject_id}` - Get chapters for subject
- `POST /quiz/start` - Start new quiz session
- `GET /quiz/{session_id}/questions` - Get quiz questions
- `POST /quiz/answer` - Submit answer
- `POST /quiz/complete` - Complete quiz
- `GET /quiz/{session_id}/review` - Review answers

### Analytics:
- `GET /analytics/dau` - Daily active users
- `GET /analytics/wau` - Weekly active users
- `GET /analytics/questions-metrics` - Questions served/answered
- `GET /analytics/avg-response-time` - Average response time
- `GET /analytics/completion-rate` - Quiz completion rate
- `GET /analytics/peak-hours` - Peak activity hours
- `GET /analytics/dropoff` - Drop-off analysis

## 🎯 Perfect for Fresher Interview

This project demonstrates:
- **Full-stack development** (React + FastAPI + MongoDB)
- **RESTful API design** with proper HTTP methods
- **Database modeling** and relationships
- **Analytics implementation** with aggregation pipelines
- **Time-based data tracking** for user behavior analysis
- **Clean, professional UI** with icons and proper UX
- **Proper project structure** and code organization

## 🐛 Troubleshooting

### Backend Issues:
- **MongoDB Connection Error:** Ensure MongoDB is running on localhost:27017
- **Import Errors:** Make sure virtual environment is activated
- **Port 8000 in use:** Change port in uvicorn command

### Frontend Issues:
- **API Connection Error:** Ensure backend is running on port 8000
- **Build Errors:** Delete node_modules and run `npm install` again

### Database Issues:
- **No data showing:** Run the seed script: `python -m app.db.seed`
- **Analytics not working:** Ensure historical data is seeded properly

## 📝 Notes for Recruiters

This is a **production-ready quiz platform** that demonstrates:
- Modern web development practices
- Proper separation of concerns
- Scalable architecture
- Real-world analytics implementation
- Professional UI/UX design

The application is built with simplicity and clarity in mind, perfect for showcasing fundamental full-stack development skills while maintaining professional quality.