from langchain.tools import tool
from sqlalchemy.orm import Session
from crud import update_interaction, get_interaction
from schemas import HCPInteractionUpdate
from db import SessionLocal

@tool
def edit_interaction(interaction_id: int, **kwargs) -> str:
    """
    Updates an existing HCP interaction in the database.
    
    Args:
        interaction_id: ID of the interaction to update
        **kwargs: Fields to update (hcp_name, interaction_type, notes, sentiment, follow_up)
    
    Returns:
        Success message with updated interaction details
    """
    try:
        db = SessionLocal()
        
        # Check if interaction exists
        existing = get_interaction(db, interaction_id)
        if not existing:
            db.close()
            return f"Interaction with ID {interaction_id} not found"
        
        # Update interaction
        interaction_update = HCPInteractionUpdate(**kwargs)
        updated_interaction = update_interaction(db, interaction_id, interaction_update)
        db.close()
        
        return f"Successfully updated interaction {interaction_id} with {existing.hcp_name}"
    except Exception as e:
        return f"Error updating interaction: {str(e)}"
