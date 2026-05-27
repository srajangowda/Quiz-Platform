# 🎯 Quiz Platform - Full Stack Application

A modern, interactive quiz platform built with **React**, **FastAPI**, and **MongoDB**. Features comprehensive analytics, real-time data tracking, and a clean, professional interface perfect for educational assessments.

![Quiz Platform](https://img.shields.io/badge/Status-Production%20Ready-brightgreen)
![React](https://img.shields.io/badge/React-18+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Latest-green)
![MongoDB](https://img.shields.io/badge/MongoDB-Latest-green)

## 🚀 Live Demo

- **Frontend:** [Quiz Platform](https://your-deployed-url.com)
- **API Documentation:** [API Docs](https://your-api-url.com/docs)

## ✨ Features

### 🎓 Core Functionality
- **No Authentication Required** - Guest user system
- **Multiple Choice Questions** - Single correct answer format
- **Sequential Question Flow** - One question at a time
- **Real-time Response Tracking** - Precise timing analytics
- **Instant Results** - Immediate feedback and scoring
- **Answer Review** - Detailed question-by-question analysis

### 📊 Advanced Analytics
- **Daily/Weekly Active Users** - User engagement metrics
- **Response Time Analysis** - Performance insights
- **Completion Rate Tracking** - Drop-off analysis
- **Peak Activity Hours** - Usage pattern identification
- **Question-level Analytics** - Individual question performance

### 🎨 Modern UI/UX
- **Clean, Professional Design** - Intuitive interface
- **Dark/Light Theme Support** - User preference options
- **Responsive Layout** - Works on all devices
- **Interactive Charts** - Beautiful data visualizations
- **Loading States & Animations** - Smooth user experience

## 🛠️ Tech Stack

### Frontend
- **React 18** - Modern UI library
- **Vite** - Fast build tool
- **Tailwind CSS** - Utility-first styling
- **Lucide React** - Beautiful icons
- **Recharts** - Data visualization
- **Axios** - HTTP client

### Backend
- **FastAPI** - High-performance Python API
- **MongoDB** - NoSQL database
- **Motor** - Async MongoDB driver
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

### Development Tools
- **Docker** - Containerization
- **Git** - Version control
- **ESLint** - Code linting
- **Prettier** - Code formatting

## 📁 Project Structure

```
QUIZ-PLATFORM/
├── 📁 backend/                 # FastAPI Backend
│   ├── 📁 app/
│   │   ├── 📁 db/             # Database connection & seeding
│   │   ├── 📁 routes/         # API endpoints
│   │   ├── 📁 schemas/        # Pydantic models
│   │   ├── 📁 services/       # Business logic
│   │   └── 📄 main.py         # FastAPI app
│   └── 📄 requirements.txt    # Python dependencies
├── 📁 src/                    # React Frontend
│   ├── 📁 components/         # Reusable components
│   ├── 📁 pages/             # Page components
│   ├── 📁 context/           # React context
│   ├── 📁 hooks/             # Custom hooks
│   └── 📁 services/          # API services
├── 📄 package.json           # Node.js dependencies
└── 📄 README.md             # Project documentation
```

## 🚀 Quick Start

### Prerequisites
- **Python 3.10+**
- **Node.js 18+**
- **MongoDB** (local or Atlas)

### 1. Clone Repository
```bash
git clone https://github.com/srajangowda/Quiz-Platform.git
cd Quiz-Platform
```

### 2. Backend Setup
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux
pip install -r requirements.txt
```

### 3. Database Setup
```bash
# Seed database with sample data
python -m app.db.seed
```

### 4. Start Backend
```bash
python -m uvicorn app.main:app --reload --port 8000
```

### 5. Frontend Setup
```bash
# In project root
npm install
npm run dev
```

### 6. Access Application
- **Frontend:** http://localhost:5173
- **API Docs:** http://localhost:8000/docs

## 📊 Sample Data

The application comes pre-loaded with:
- **3 Exam Categories** (Science, Humanities, Commerce)
- **10 Subjects** (Physics, Chemistry, Mathematics, etc.)
- **30 Chapters** (3 per subject)
- **210 Questions** (7 per chapter)
- **14 Days of Analytics Data** (500+ sessions, 7,500+ responses)

## 🔌 API Endpoints

### Quiz Management
```http
GET    /exams                           # List all exams
GET    /subjects/{exam_id}              # Get subjects for exam
GET    /chapters/{subject_id}           # Get chapters for subject
POST   /quiz/start                     # Start new quiz session
GET    /quiz/{session_id}/questions    # Get quiz questions
POST   /quiz/answer                    # Submit answer
POST   /quiz/complete                  # Complete quiz
GET    /quiz/{session_id}/review       # Review answers
```

### Analytics
```http
GET    /analytics/dau                  # Daily active users
GET    /analytics/wau                  # Weekly active users
GET    /analytics/questions-metrics    # Questions served/answered
GET    /analytics/avg-response-time    # Average response time
GET    /analytics/completion-rate      # Quiz completion rate
GET    /analytics/peak-hours          # Peak activity hours
GET    /analytics/dropoff             # Drop-off analysis
```

## 🧪 Testing

### Automated Testing
```bash
# Test all API endpoints
python test_backend.py
```

### Manual Testing Flow
1. Browse exam categories
2. Select subject and chapter
3. Take quiz (answer questions)
4. View results and analytics
5. Review answers

## 🐳 Docker Deployment

### Using Docker Compose
```bash
docker-compose up --build
```

### Individual Containers
```bash
# Backend
cd backend
docker build -t quiz-backend .
docker run -p 8000:8000 quiz-backend

# Frontend
docker build -t quiz-frontend .
docker run -p 3000:3000 quiz-frontend
```

## 🌟 Key Highlights

### For Recruiters & Developers
- **Production-Ready Code** - Clean, maintainable, and scalable
- **Modern Architecture** - Best practices and design patterns
- **Comprehensive Analytics** - Real business intelligence features
- **Professional UI/UX** - Industry-standard design
- **Full Documentation** - Complete setup and usage guides
- **Testing Coverage** - Automated and manual testing strategies

### Technical Excellence
- **Async/Await Patterns** - Efficient database operations
- **RESTful API Design** - Standard HTTP methods and status codes
- **Data Validation** - Pydantic schemas for type safety
- **Error Handling** - Graceful error management
- **Performance Optimization** - Efficient queries and caching
- **Security Best Practices** - Input validation and sanitization

## 📈 Analytics Dashboard

The platform includes a comprehensive analytics dashboard featuring:

- **📊 User Engagement Metrics** - DAU, WAU, session duration
- **⏱️ Performance Analytics** - Response times, completion rates
- **📉 Drop-off Analysis** - Question-level abandonment tracking
- **🕐 Usage Patterns** - Peak activity hours and trends
- **📋 Question Analytics** - Individual question performance

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Srajan Gowda**
- GitHub: [@srajangowda](https://github.com/srajangowda)
- LinkedIn: [Your LinkedIn Profile](https://linkedin.com/in/yourprofile)

## 🙏 Acknowledgments

- Built with modern web technologies
- Inspired by educational assessment platforms
- Designed for scalability and maintainability

---

⭐ **Star this repository if you found it helpful!**