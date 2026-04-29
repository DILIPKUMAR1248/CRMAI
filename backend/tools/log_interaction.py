from langchain.tools import tool
from sqlalchemy.orm import Session
from crud import create_interaction
from schemas import HCPInteractionCreate
from db import SessionLocal
import json

@tool
def log_interaction(hcp_name: str, interaction_type: str, notes: str, sentiment: str = "", follow_up: str = "") -> str:
    """
    Extracts and saves a new HCP interaction to the database.
    
    Args:
        hcp_name: Name of the healthcare professional
        interaction_type: Type of interaction (visit, call, email, etc.)
        notes: Detailed notes about the interaction
        sentiment: Sentiment of the interaction (positive, negative, neutral, etc.)
        follow_up: Follow-up actions or timeline
    
    Returns:
        Success message with interaction details
    """
    try:
        db = SessionLocal()
        interaction_data = HCPInteractionCreate(
            hcp_name=hcp_name,
            interaction_type=interaction_type,
            notes=notes,
            sentiment=sentiment if sentiment else None,
            follow_up=follow_up if follow_up else None
        )
        
        saved_interaction = create_interaction(db, interaction_data)
        db.close()
        
        return f"Successfully logged interaction with {hcp_name}. Interaction ID: {saved_interaction.id}"
    except Exception as e:
        return f"Error logging interaction: {str(e)}"
