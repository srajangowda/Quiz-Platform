# WhatsApp-Style Quiz Platform 💬🤖📊

A premium, highly-interactive, full-stack **WhatsApp-Style Quiz Assessment Platform** built on React, FastAPI, and MongoDB. The system simulates a real-time WhatsApp conversation with an **Assessment Bot** that delivers questions, processes answers, computes click response latencies, and provides beautiful aggregations on a customized analytics dashboard.

---

## 🚀 Key Highlights & Design Elements

1. **WhatsApp Aesthetic & Theme**: Custom CSS wallpapers, chat listings mimicking chat threads, green double checks representing unread chapter assessments, and outgoing answer selections styled as green outgoing speech bubbles with double blue check receipts!
2. **Programmatic sound synthesizer**: Uses the browser's native **Web Audio API** to synthesize real-time, low-latency chimes for:
   - Option clicks (crisp high-pass click).
   - Double blue checks (WhatsApp's signature high-pitch dual chirp).
   - Correct answers (ascending pleasant major chord).
   - Incorrect answers (low-frequency square wave buzz).
   - Victory completion (rising arpeggio fanfare).
   This eliminates broken static asset paths and CORS download latency!
3. **Optimized Aggregations**: Efficient MongoDB pipeline queries computing Daily Active Users (DAU), Weekly Active Users (WAU), Peak Activity Hours, and a detailed **Question-by-Question Drop-off Funnel** to identify which questions cause students to exit.
4. **Historical Seeding Engine**: A dual-purpose CLI / API seeder powered by `Faker` that populates 3 exams, 10 subjects, 30 chapters, 210 questions, and **14 days of backfilled simulated user histories** (500+ sessions, 7,500+ events) so the analytics graphs look stunning instantly.
5. **Question timers**: Fully customizable countdown timers per question (default 30s) which auto-submit an empty response on time-out to maintain fluidity.

---

## 📂 Project Architecture

```
QUIZ-PLATFORM/
├── backend/
│   ├── app/
│   │   ├── db/
│   │   │   ├── mongodb.py        # Async Motor Atlas client connection lifecycle
│   │   │   └── seed.py           # Historical telemetry seeder script
│   │   ├── models/
│   │   ├── routes/
│   │   │   ├── exams.py          # /exams REST routers
│   │   │   ├── subjects.py       # /subjects REST routers
│   │   │   ├── chapters.py       # /chapters REST routers
│   │   │   ├── quiz.py           # Active session, answer submissions, & reviews
│   │   │   └── analytics.py      # DAU, WAU, Peak Hours, Dropoffs aggregations
│   │   ├── schemas/              # Pydantic schemas validating API payloads
│   │   ├── services/
│   │   │   └── analytics_service.py # Core MongoDB Aggregation Pipelines
│   │   ├── main.py               # FastAPI entry coordinator & CORS middleware
│   │   └── config.py             # Settings validation via Pydantic BaseSettings
│   ├── .env                      # Database credentials config
│   └── requirements.txt          # Python package manifest
├── src/                          # Vite React Front-End
│   ├── components/               # Specialized modular UI cards
│   ├── context/
│   │   └── QuizContext.jsx       # Persistent guest ID, themes, & states
│   ├── hooks/
│   │   └── useSound.js           # Web Audio API programmatic sound synthesizer
│   ├── layouts/
│   │   └── MainLayout.jsx        # Mock mobile viewport & WhatsApp header shell
│   ├── pages/
│   │   ├── Home.jsx              # Exams chats listing
│   │   ├── Subjects.jsx          # Subjects chats listing
│   │   ├── Chapters.jsx          # Chapters card listings
│   │   ├── Quiz.jsx              # Scrollable chat simulation room
│   │   ├── Result.jsx            # Group-info scoreboard & review feeds
│   │   └── Analytics.jsx         # Interactive Recharts dashboard
│   ├── services/
│   │   └── api.js                # Axios configuration pointing to port 8000
│   ├── App.jsx                   # React Router Coordinator
│   ├── index.css                 # Global classes & slide-in entry animations
│   └── main.jsx
├── package.json                  # Front-end packages manifest
├── tailwind.config.js            # Extends custom WhatsApp color hexes
├── Dockerfile                    # Containerization config
└── docker-compose.yml            # Multi-container stack setup
```

---

## 🛠️ Local Installation & Setup

### Prerequisites
- Python 3.10+
- Node.js 18+
- MongoDB instance running locally on port 27017 or a MongoDB Atlas cluster URI.

### Step 1: Set up the Backend
1. Open a terminal inside the `/backend` folder:
   ```bash
   cd backend
   ```
2. Create a virtual environment and activate it:
   ```bash
   # Windows:
   python -m venv venv
   venv\Scripts\activate
   
   # Mac/Linux:
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Verify your `.env` settings. If you want to use MongoDB Atlas, paste your connection URI:
   ```env
   MONGODB_URL=mongodb+srv://<user>:<password>@cluster0.abcde.mongodb.net/quiz_platform?retryWrites=true&w=majority
   ```
   If running local MongoDB, keep the default localhost URI.
5. Seed the database with 14 days of realistic analytics data:
   ```bash
   python -m app.db.seed
   ```
6. Launch the FastAPI server:
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```
   The backend documentation is now available at `http://localhost:8000/docs`.

### Step 2: Set up the Front-End
1. Open a new terminal in the root directory:
   ```bash
   npm install
   ```
2. Launch the Vite development server:
   ```bash
   npm run dev
   ```
3. Open your browser and navigate to `http://localhost:5173`. You will see the WhatsApp shell running!

---

## 🐳 Docker Deployment Setup

A multi-container setup is available using `docker-compose`. This runs MongoDB, the FastAPI backend, and the React Vite front-end in an isolated stack.

1. Build and boot the stack from the root directory:
   ```bash
   docker-compose up --build
   ```
2. Access the front-end at `http://localhost:3000` and the API docs at `http://localhost:8000/docs`.

---

## 🔌 API Documentation Summary

### 📖 Quiz Core Group
- **`GET /exams`**: Lists all available exam streams.
- **`GET /subjects/{exam_id}`**: Lists subjects matching target exam ID.
- **`GET /chapters/{subject_id}`**: Lists chapters matching target subject ID.
- **`POST /quiz/start`**: Begins a new guest session. Generates `session_id`, creates session logging, and registers `quiz_started` telemetry.
- **`GET /quiz/{session_id}/questions`**: Retrieves the list of assessment questions (hiding correct answer indices to prevent cheating!).
- **`POST /quiz/answer`**: Submits option selection. Calculates precise response latency, returns double checkmark receipt, correctness feedback, and correct option.
- **`POST /quiz/complete`**: Formally completes session and returns final score percentage, correct/wrong details, and average speed.
- **`GET /quiz/{session_id}/review`**: Displays questions along with correct answers and the guest answers side-by-side for feedback review.

### 📊 Analytics Group
- **`GET /analytics/dau`**: Line chart coordinates representing Daily Active Users.
- **`GET /analytics/wau`**: Line chart coordinates representing Weekly Active Users.
- **`GET /analytics/questions-metrics`**: Counts total served vs total answered.
- **`GET /analytics/avg-response-time`**: Average delay in submitting option selections.
- **`GET /analytics/completion-rate`**: Donut chart coordinates representing finished vs abandoned sessions.
- **`GET /analytics/peak-hours`**: Hour of the day frequency coordinates (0-23).
- **`GET /analytics/dropoff`**: Vertical bar chart coordinates mapping drop-offs at Q1 through Q10.

### ⚙️ Database Maintenance
- **`POST /db/seed`**: Dynamic endpoint allowing you to re-seed/refresh the database and backfill mock telemetry directly from the frontend dashboard!

---

## ☁️ Production Cloud Deployment Guide

### Database: MongoDB Atlas
1. Create a free M0 tier cluster on [MongoDB Atlas](https://www.mongodb.com/cloud/atlas).
2. Create a database user and capture the connection URI.
3. In Network Access, allow access from IP `0.0.0.0/0` (required for Render/Railway deployment).

### Backend: Render / Railway
1. Push the code to a Git repository.
2. Link your repo to [Render](https://render.com) as a **Web Service**.
3. Set the Environment Variables:
   - `MONGODB_URL`: Your verified Atlas connection URI.
   - `DATABASE_NAME`: `quiz_platform`.
4. Render will auto-build the FastAPI server using the `backend/requirements.txt` manifest.

### Front-End: Vercel
1. Link your repo to [Vercel](https://vercel.com).
2. Configure Environment Variables:
   - `VITE_API_URL`: The production URL of your Render Web Service.
3. Vercel will compile and host the static Vite folder.
