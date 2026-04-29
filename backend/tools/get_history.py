from langchain.tools import tool
from sqlalchemy.orm import Session
from crud import get_interactions_by_hcp, get_all_interactions
from db import SessionLocal

@tool
def get_hcp_history(hcp_name: str, limit: int = 10) -> str:
    """
    Fetches past interactions with a specific HCP.
    
    Args:
        hcp_name: Name of the healthcare professional to search for
        limit: Maximum number of interactions to return (default: 10)
    
    Returns:
        Formatted string containing interaction history
    """
    try:
        db = SessionLocal()
        interactions = get_interactions_by_hcp(db, hcp_name, limit=limit)
        db.close()
        
        if not interactions:
            return f"No previous interactions found with {hcp_name}"
        
        history = f"Interaction History with {hcp_name}:\n\n"
        for i, interaction in enumerate(interactions, 1):
            history += f"{i}. Date: {interaction.created_at.strftime('%Y-%m-%d')}\n"
            history += f"   Type: {interaction.interaction_type}\n"
            history += f"   Notes: {interaction.notes}\n"
            if interaction.sentiment:
                history += f"   Sentiment: {interaction.sentiment}\n"
            if interaction.follow_up:
                history += f"   Follow-up: {interaction.follow_up}\n"
            history += "\n"
        
        return history
    except Exception as e:
        return f"Error fetching history: {str(e)}"
