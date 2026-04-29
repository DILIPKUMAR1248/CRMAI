# 🚀 Quick Start Guide

## 📋 Prerequisites
- Python 3.8+ installed
- Node.js 18+ installed
- Groq API Key (get from https://console.groq.com/)

## ⚡ Quick Setup (Windows)

### 1. Backend Setup
```bash
# Run the setup script
setup.bat

# After setup, edit backend\.env file
# Add your GROQ_API_KEY=your_key_here
```

### 2. Start Services
```bash
# Terminal 1: Start Backend
start_backend.bat

# Terminal 2: Start Frontend  
start_frontend.bat
```

### 3. Access Application
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## 🧪 Test the System

### Example Chat Message
Try this in the AI Chat:
```
Met Dr Sharma today, discussed diabetes drug, he is interested but concerned about pricing.
```

### Expected AI Response
The AI should extract and log:
- HCP Name: Dr Sharma
- Interaction Type: visit
- Notes: Discussed diabetes drug
- Sentiment: Interested but price-sensitive
- Follow-up: Next week

## 🔧 Manual Setup (If Scripts Don't Work)

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
# Create .env file with GROQ_API_KEY
uvicorn main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## 📱 Features to Test

1. **AI Chat Logging** - Natural language interaction logging
2. **Manual Form** - Structured data entry
3. **Interactions List** - View all logged interactions
4. **Real-time Updates** - See interactions appear immediately after logging

## 🐛 Troubleshooting

### Backend Issues
- Make sure Python is installed and in PATH
- Check that GROQ_API_KEY is set in .env file
- Verify port 8000 is not in use

### Frontend Issues
- Make sure Node.js is installed
- Check that port 5173 is not in use
- Clear browser cache if needed

### Database Issues
- SQLite database (test.db) will be created automatically
- For PostgreSQL, update DATABASE_URL in .env

## 🎯 Demo Flow

1. **Start with AI Chat** - Show natural language processing
2. **Try Manual Form** - Demonstrate structured entry
3. **View Interactions** - Show data persistence
4. **Test Different Scenarios**:
   - "Called Dr Patel about new medication, she wants samples"
   - "Email sent to Dr Kumar regarding conference invitation"
   - "Meeting with Dr Singh, positive feedback on product"

## 📞 Support

If you encounter issues:
1. Check the console output for error messages
2. Verify all dependencies are installed
3. Ensure API keys are correctly configured
4. Check network connectivity for Groq API calls
