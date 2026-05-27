@echo off
echo Starting Quiz Platform Backend...
echo ================================

cd backend

echo Activating virtual environment...
call venv\\Scripts\\activate

echo Starting FastAPI server...
echo Server will be available at: http://localhost:8000
echo API Documentation: http://localhost:8000/docs
echo.

python -m uvicorn app.main:app --reload --port 8000