import React, { useEffect } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { fetchInteractions } from '../features/interactions/interactionsSlice';

const InteractionsList = () => {
  const dispatch = useDispatch();
  const { interactions, loading, error } = useSelector((state) => state.interactions);

  useEffect(() => {
    dispatch(fetchInteractions());
  }, [dispatch]);

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  const getSentimentColor = (sentiment) => {
    if (!sentiment) return '#6b7280';
    
    const colors = {
      positive: '#10b981',
      negative: '#ef4444',
      neutral: '#6b7280',
      interested: '#3b82f6',
      concerned: '#f59e0b',
      hesitant: '#8b5cf6'
    };
    return colors[sentiment.toLowerCase()] || '#6b7280';
  };

  const getInteractionTypeIcon = (type) => {
    const icons = {
      visit: '🏥',
      call: '📞',
      email: '📧',
      meeting: '👥',
      conference: '🎤',
      other: '📝'
    };
    return icons[type] || '📝';
  };

  if (loading && interactions.length === 0) {
    return (
      <div className="interactions-list">
        <h3>Recent Interactions</h3>
        <div style={{ textAlign: 'center', padding: '2rem' }}>
          <div className="loading"></div>
          <p style={{ marginTop: '1rem' }}>Loading interactions...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="interactions-list">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
        <h3>Recent Interactions</h3>
        <button 
          className="btn btn-secondary"
          onClick={() => dispatch(fetchInteractions())}
          style={{ fontSize: '0.875rem', padding: '0.5rem 1rem' }}
        >
          Refresh
        </button>
      </div>

      {error && (
        <div className="error-message" style={{ 
          background: '#fca5a5', 
          color: '#991b1b', 
          padding: '0.75rem', 
          borderRadius: '4px', 
          marginBottom: '1rem' 
        }}>
          Error: {error}
        </div>
      )}

      {interactions.length === 0 ? (
        <div className="empty-state" style={{ 
          textAlign: 'center', 
          padding: '2rem', 
          color: '#6b7280' 
        }}>
          <p>No interactions logged yet.</p>
          <p>Start by using the chat interface or manual form to log your first interaction!</p>
        </div>
      ) : (
        <div className="interactions-grid">
          {interactions.map((interaction) => (
            <div key={interaction.id} className="interaction-item">
              <div className="interaction-header" style={{ 
                display: 'flex', 
                justifyContent: 'space-between', 
                alignItems: 'flex-start',
                marginBottom: '0.75rem'
              }}>
                <div>
                  <h4 style={{ margin: 0, color: '#1f2937' }}>
                    {getInteractionTypeIcon(interaction.interaction_type)} {interaction.hcp_name}
                  </h4>
                  <div className="interaction-meta">
                    <span style={{ color: '#6b7280', fontSize: '0.875rem' }}>
                      {formatDate(interaction.created_at)}
                    </span>
                    <span 
                      style={{ 
                        background: getSentimentColor(interaction.sentiment), 
                        color: 'white', 
                        padding: '0.125rem 0.5rem', 
                        borderRadius: '12px', 
                        fontSize: '0.75rem',
                        fontWeight: '500'
                      }}
                    >
                      {interaction.sentiment || 'No sentiment'}
                    </span>
                  </div>
                </div>
                <span 
                  style={{ 
                    background: '#f3f4f6', 
                    color: '#6b7280', 
                    padding: '0.25rem 0.75rem', 
                    borderRadius: '12px', 
                    fontSize: '0.75rem',
                    fontWeight: '500'
                  }}
                >
                  {interaction.interaction_type}
                </span>
              </div>
              
              <div className="interaction-content">
                <p style={{ 
                  margin: '0 0 0.75rem 0', 
                  color: '#374151',
                  lineHeight: '1.5'
                }}>
                  {interaction.notes}
                </p>
                
                {interaction.follow_up && (
                  <div style={{ 
                    background: '#fef3c7', 
                    border: '1px solid #fbbf24', 
                    padding: '0.5rem', 
                    borderRadius: '4px',
                    fontSize: '0.875rem',
                    color: '#92400e'
                  }}>
                    <strong>Follow-up:</strong> {interaction.follow_up}
                  </div>
                )}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default InteractionsList;
