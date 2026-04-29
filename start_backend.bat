@echo off
echo Starting AI-First CRM Backend...

cd backend

echo Activating virtual environment...
call venv\Scripts\activate

echo Starting FastAPI server...
echo Server will be available at: http://localhost:8000
echo API Docs available at: http://localhost:8000/docs
echo.
echo Press Ctrl+C to stop the server
echo.

uvicorn main:app --reload --host 0.0.0.0 --port 8000
