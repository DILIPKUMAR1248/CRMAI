import React, { useState } from 'react';
import ChatInterface from './components/ChatInterface';
import InteractionForm from './components/InteractionForm';
import InteractionsList from './components/InteractionsList';

function App() {
  const [activeTab, setActiveTab] = useState('chat');

  return (
    <div className="container">
      <header className="header">
        <h1>🚀 AI-First CRM</h1>
        <p>Healthcare Professional Interaction Management System</p>
      </header>

      <div className="tabs">
        <button
          className={`tab ${activeTab === 'chat' ? 'active' : ''}`}
          onClick={() => setActiveTab('chat')}
        >
          💬 AI Chat
        </button>
        <button
          className={`tab ${activeTab === 'form' ? 'active' : ''}`}
          onClick={() => setActiveTab('form')}
        >
          🧾 Manual Form
        </button>
        <button
          className={`tab ${activeTab === 'list' ? 'active' : ''}`}
          onClick={() => setActiveTab('list')}
        >
          📋 Interactions
        </button>
      </div>

      <div className="tab-content">
        {activeTab === 'chat' && <ChatInterface />}
        {activeTab === 'form' && <InteractionForm />}
        {activeTab === 'list' && <InteractionsList />}
      </div>

      <footer style={{ 
        marginTop: '2rem', 
        paddingTop: '1rem', 
        borderTop: '1px solid #e5e7eb',
        textAlign: 'center',
        color: '#6b7280',
        fontSize: '0.875rem'
      }}>
        <p>Powered by LangGraph + Groq AI • Built with React & FastAPI</p>
      </footer>
    </div>
  );
}

export default App;
