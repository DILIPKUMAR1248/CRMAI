@echo off
echo Setting up AI-First CRM Backend...

cd backend

echo Creating Python virtual environment...
python -m venv venv

echo Activating virtual environment...
call venv\Scripts\activate

echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Setup complete! Please:
echo 1. Copy .env.example to .env
echo 2. Edit .env with your GROQ_API_KEY
echo 3. Run 'start_backend.bat' to start the server
echo.
pause
