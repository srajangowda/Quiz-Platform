@echo off
echo Seeding Quiz Platform Database...
echo =================================

cd backend

echo Activating virtual environment...
call venv\\Scripts\\activate

echo Running database seeder...
python -m app.db.seed

echo.
echo Database seeding completed!
pause