from langchain.tools import tool
from sqlalchemy.orm import Session
from crud import get_interactions_by_hcp
from db import SessionLocal

@tool
def suggest_next_action(hcp_name: str) -> str:
    """
    AI-powered recommendation for the next step with an HCP based on interaction history.
    
    Args:
        hcp_name: Name of the healthcare professional
    
    Returns:
        AI-generated recommendation for next action
    """
    try:
        db = SessionLocal()
        interactions = get_interactions_by_hcp(db, hcp_name, limit=5)
        db.close()
        
        if not interactions:
            return f"No previous interactions with {hcp_name}. Consider scheduling an initial meeting or call to introduce yourself and your products."
        
        # Analyze recent interactions to suggest next action
        latest_interaction = interactions[0]
        
        # Check if follow-up was mentioned
        if latest_interaction.follow_up:
            return f"Based on your last interaction, you planned to: {latest_interaction.follow_up}. This should be your immediate next step."
        
        # Analyze sentiment and notes for suggestions
        suggestions = []
        
        if latest_interaction.sentiment and "negative" in latest_interaction.sentiment.lower():
            suggestions.append("Consider addressing any concerns raised in your last interaction")
        
        if "interested" in latest_interaction.notes.lower() or "positive" in str(latest_interaction.sentiment).lower():
            suggestions.append("Follow up with additional information or samples")
        
        if "pricing" in latest_interaction.notes.lower() or "cost" in latest_interaction.notes.lower():
            suggestions.append("Prepare pricing information or discuss formulary options")
        
        if "next week" in str(latest_interaction.follow_up).lower() or "soon" in latest_interaction.notes.lower():
            suggestions.append("Schedule a follow-up meeting as discussed")
        
        if not suggestions:
            suggestions.append("Reach out to maintain the relationship and discuss new developments")
        
        return f"Recommended next action with {hcp_name}: {suggestions[0]}"
        
    except Exception as e:
        return f"Error generating suggestion: {str(e)}"
