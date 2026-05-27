FROM python:3.10-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy backend files
COPY . .

EXPOSE 8000

# Set environment variable defaults
ENV HOST=0.0.0.0
ENV PORT=8000
ENV MONGODB_URL=mongodb://localhost:27017/quiz_platform
ENV DATABASE_NAME=quiz_platform

# Start FastAPI server
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
