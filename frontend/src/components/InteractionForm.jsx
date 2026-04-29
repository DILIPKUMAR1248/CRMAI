import React, { useState } from 'react';
import { useDispatch } from 'react-redux';
import { createNewInteraction } from '../features/interactions/interactionsSlice';

const InteractionForm = () => {
  const [formData, setFormData] = useState({
    hcp_name: '',
    interaction_type: 'visit',
    notes: '',
    sentiment: '',
    follow_up: ''
  });
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [submitMessage, setSubmitMessage] = useState('');
  
  const dispatch = useDispatch();

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsSubmitting(true);
    setSubmitMessage('');

    try {
      await dispatch(createNewInteraction(formData)).unwrap();
      setSubmitMessage('Interaction successfully logged!');
      setFormData({
        hcp_name: '',
        interaction_type: 'visit',
        notes: '',
        sentiment: '',
        follow_up: ''
      });
    } catch (error) {
      setSubmitMessage(`Error: ${error}`);
    } finally {
      setIsSubmitting(false);
      setTimeout(() => setSubmitMessage(''), 3000);
    }
  };

  return (
    <div className="interaction-form">
      <h3>Log Interaction Manually</h3>
      
      {submitMessage && (
        <div className={`alert ${submitMessage.includes('Error') ? 'error' : 'success'}`}
             style={{ 
               padding: '0.75rem', 
               borderRadius: '4px', 
               marginBottom: '1rem',
               background: submitMessage.includes('Error') ? '#fca5a5' : '#86efac',
               color: submitMessage.includes('Error') ? '#991b1b' : '#166534'
             }}>
          {submitMessage}
        </div>
      )}

      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label htmlFor="hcp_name">HCP Name *</label>
          <input
            type="text"
            id="hcp_name"
            name="hcp_name"
            value={formData.hcp_name}
            onChange={handleChange}
            required
            placeholder="e.g., Dr Sharma"
          />
        </div>

        <div className="form-group">
          <label htmlFor="interaction_type">Interaction Type *</label>
          <select
            id="interaction_type"
            name="interaction_type"
            value={formData.interaction_type}
            onChange={handleChange}
            required
          >
            <option value="visit">Visit</option>
            <option value="call">Phone Call</option>
            <option value="email">Email</option>
            <option value="meeting">Meeting</option>
            <option value="conference">Conference</option>
            <option value="other">Other</option>
          </select>
        </div>

        <div className="form-group">
          <label htmlFor="notes">Notes *</label>
          <textarea
            id="notes"
            name="notes"
            value={formData.notes}
            onChange={handleChange}
            required
            rows={4}
            placeholder="Describe the interaction details..."
          />
        </div>

        <div className="form-group">
          <label htmlFor="sentiment">Sentiment</label>
          <select
            id="sentiment"
            name="sentiment"
            value={formData.sentiment}
            onChange={handleChange}
          >
            <option value="">Select sentiment...</option>
            <option value="positive">Positive</option>
            <option value="negative">Negative</option>
            <option value="neutral">Neutral</option>
            <option value="interested">Interested</option>
            <option value="concerned">Concerned</option>
            <option value="hesitant">Hesitant</option>
          </select>
        </div>

        <div className="form-group">
          <label htmlFor="follow_up">Follow-up Action</label>
          <input
            type="text"
            id="follow_up"
            name="follow_up"
            value={formData.follow_up}
            onChange={handleChange}
            placeholder="e.g., Follow up next week, Send samples, Schedule meeting"
          />
        </div>

        <button 
          type="submit" 
          className="btn btn-primary"
          disabled={isSubmitting}
          style={{ width: '100%' }}
        >
          {isSubmitting ? 'Logging...' : 'Log Interaction'}
        </button>
      </form>
    </div>
  );
};

export default InteractionForm;
