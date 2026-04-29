import React, { useState, useRef, useEffect } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { sendChatMessage, clearMessages } from '../features/chat/chatSlice';

const ChatInterface = () => {
  const [inputMessage, setInputMessage] = useState('');
  const dispatch = useDispatch();
  const { messages, loading, error } = useSelector((state) => state.chat);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (inputMessage.trim() && !loading) {
      const message = inputMessage.trim();
      setInputMessage('');
      dispatch(sendChatMessage(message));
    }
  };

  const handleClearChat = () => {
    dispatch(clearMessages());
  };

  const formatTimestamp = (timestamp) => {
    return new Date(timestamp).toLocaleTimeString([], { 
      hour: '2-digit', 
      minute: '2-digit' 
    });
  };

  return (
    <div className="chat-container">
      <div className="chat-header">
        <h3>AI Chat Assistant</h3>
        <button 
          className="btn btn-secondary" 
          onClick={handleClearChat}
          style={{ fontSize: '0.875rem', padding: '0.5rem 1rem' }}
        >
          Clear Chat
        </button>
      </div>
      
      <div className="chat-messages">
        {messages.length === 0 ? (
          <div className="chat-message ai-message">
            <p>Hello! I'm your AI assistant for logging HCP interactions. You can:</p>
            <ul style={{ textAlign: 'left', marginTop: '0.5rem' }}>
              <li>Describe an interaction in natural language</li>
              <li>Ask for interaction history with an HCP</li>
              <li>Request suggestions for next actions</li>
              <li>Get summaries of interactions</li>
            </ul>
            <p style={{ marginTop: '0.5rem' }}>Try: "Met Dr Sharma today, discussed diabetes drug, he is interested but concerned about pricing."</p>
          </div>
        ) : (
          messages.map((message) => (
            <div
              key={message.id}
              className={`chat-message ${message.type === 'user' ? 'user-message' : message.type === 'error' ? 'error-message' : 'ai-message'}`}
            >
              <p>{message.content}</p>
              <div className="message-timestamp">
                {formatTimestamp(message.timestamp)}
              </div>
              {message.interaction && (
                <div className="interaction-summary" style={{ 
                  marginTop: '0.5rem', 
                  padding: '0.5rem', 
                  background: 'rgba(255,255,255,0.1)', 
                  borderRadius: '4px',
                  fontSize: '0.875rem'
                }}>
                  <strong>✓ Interaction logged:</strong> {message.interaction.hcp_name}
                </div>
              )}
            </div>
          ))
        )}
        
        {loading && (
          <div className="chat-message ai-message">
            <div className="loading"></div>
            <p style={{ marginLeft: '0.5rem' }}>Thinking...</p>
          </div>
        )}
        
        {error && (
          <div className="chat-message error-message" style={{ background: '#fca5a5', color: '#991b1b' }}>
            <p>{error}</p>
          </div>
        )}
        
        <div ref={messagesEndRef} />
      </div>
      
      <form onSubmit={handleSubmit} className="chat-input-container">
        <input
          type="text"
          value={inputMessage}
          onChange={(e) => setInputMessage(e.target.value)}
          placeholder="Type your message here..."
          className="chat-input"
          disabled={loading}
        />
        <button 
          type="submit" 
          className="btn btn-primary"
          disabled={loading || !inputMessage.trim()}
        >
          {loading ? 'Sending...' : 'Send'}
        </button>
      </form>
    </div>
  );
};

export default ChatInterface;
