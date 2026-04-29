# 🚀 AI-First CRM – HCP Interaction Module

📌 **Overview**
This project is an AI-first Customer Relationship Management (CRM) system focused on Healthcare Professional (HCP) interaction management. It allows field representatives to log interactions via structured forms or AI-powered chat, with automatic data extraction using LLMs.

🎯 **Objective**
Design a system where users can log HCP interactions in a natural, flexible way, while the system:
- Understands context using AI
- Converts unstructured input into structured data  
- Stores it efficiently in a database

🧠 **Key Features**

💬 **AI Chat Logging**
- User enters natural language text
- AI extracts: HCP Name, Interaction Type, Notes, Sentiment, Follow-up
- Automatically saves to database

🧾 **Structured Form Logging**
- Manual data entry option
- Useful for precise control

🔄 **Auto Save Workflow**
- User sends message → LangGraph agent processes → LLM extracts data → Backend saves → UI updates

🛠️ **LangGraph Tools (5 Required)**

| Tool | Description |
|------|-------------|
| Log Interaction | Extracts & saves interaction |
| Edit Interaction | Updates existing data |
| Get HCP History | Fetches past interactions |
| Suggest Next Action | AI recommends next step |
| Summarize Interactions | Generates summary |

🏗️ **System Architecture**
```
Frontend (React + Redux)
        ↓
Backend (FastAPI)
        ↓
LangGraph Agent
        ↓
Groq LLM (gemma2-9b-it)
        ↓
Database (PostgreSQL / SQLite)
```

🧰 **Tech Stack**

**Frontend**
- React (Vite)
- Redux Toolkit
- Axios
- Inter Font

**Backend**
- FastAPI
- SQLAlchemy
- Python

**AI Layer**
- LangGraph
- Groq API
- gemma2-9b-it (primary)
- llama-3.3-70b (optional)

**Database**
- PostgreSQL (recommended)
- SQLite (for local testing)

📂 **Project Structure**
```
ai-crm/
│
├── backend/
│   ├── main.py
│   ├── db.py
│   ├── models.py
│   ├── crud.py
│   ├── schemas.py
│   ├── langgraph_agent.py
│   ├── requirements.txt
│   ├── .env.example
│   └── tools/
│       ├── log_interaction.py
│       ├── edit_interaction.py
│       ├── get_history.py
│       ├── suggest_next.py
│       └── summarize.py
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── ChatInterface.jsx
│   │   │   ├── InteractionForm.jsx
│   │   │   └── InteractionsList.jsx
│   │   ├── features/
│   │   │   ├── interactions/
│   │   │   └── chat/
│   │   ├── services/
│   │   │   └── api.js
│   │   ├── app/
│   │   │   └── store.js
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── package.json
│   ├── vite.config.js
│   └── index.html
│
└── README.md
```

⚙️ **Setup Instructions**

🔹 **1. Clone Repository**
```bash
git clone <your-repo-link>
cd ai-crm
```

🔹 **2. Backend Setup**
```bash
cd backend
python -m venv venv

# Activate virtual environment
Windows:
venv\Scripts\activate

Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env with your GROQ_API_KEY

# Run backend
uvicorn main:app --reload
```

🔹 **3. Frontend Setup**
```bash
cd ../frontend
npm install
npm run dev
```

🔹 **4. Access the Application**
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

🧪 **Example Interaction**

**Input:**
```
Met Dr Sharma today, discussed diabetes drug, he is interested but concerned about pricing.
```

**Output:**
```json
{
  "hcp_name": "Dr Sharma",
  "interaction_type": "visit", 
  "notes": "Discussed diabetes drug",
  "sentiment": "Interested but price-sensitive",
  "follow_up": "Next week"
}
```

🔄 **API Endpoints**

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/chat` | AI interaction processing |
| POST | `/interaction` | Manual interaction save |
| GET | `/interactions` | Get all interactions |
| GET | `/interactions/hcp/{hcp_name}` | Get HCP-specific interactions |
| GET | `/interaction/{id}` | Get specific interaction |
| PUT | `/interaction/{id}` | Update interaction |
| DELETE | `/interaction/{id}` | Delete interaction |
| GET | `/docs` | Swagger UI |

🎥 **Demo Guide**

In your demo:
1. Show UI (Chat + Form + Interactions list)
2. Enter chat input like the example above
3. Show AI response and auto-save in list
4. Show form submission workflow
5. Explain architecture briefly

🧠 **Learnings**

- AI agent orchestration using LangGraph
- LLM integration in real-world applications
- Backend API design with FastAPI
- State management using Redux Toolkit
- Building dual-mode UI (Chat + Form)

🚀 **Future Enhancements**

- Voice-based interaction logging
- Smart reminders
- Analytics dashboard
- Role-based access control
- Multi-user system
- Integration with calendar systems
- Mobile app development

📌 **Conclusion**

This project demonstrates how AI can transform traditional CRM systems by enabling:
- Faster interaction logging
- Intelligent data extraction
- Better decision support

📎 **Submission**

- GitHub Repository: [Add Link]
- Demo Video: [Add Link]
- Submission Form: Completed
