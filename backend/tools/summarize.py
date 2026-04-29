from langchain.tools import tool
from sqlalchemy.orm import Session
from crud import get_interactions_by_hcp
from db import SessionLocal

@tool
def summarize_interactions(hcp_name: str, days: int = 30) -> str:
    """
    Generates a comprehensive summary of interactions with an HCP over a specified period.
    
    Args:
        hcp_name: Name of the healthcare professional
        days: Number of days to look back (default: 30)
    
    Returns:
        AI-generated summary of interactions
    """
    try:
        db = SessionLocal()
        interactions = get_interactions_by_hcp(db, hcp_name, limit=50)
        db.close()
        
        if not interactions:
            return f"No interactions found with {hcp_name} in the specified period."
        
        # Filter interactions by date range (simplified for this example)
        from datetime import datetime, timedelta
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        recent_interactions = [i for i in interactions if i.created_at > cutoff_date]
        
        if not recent_interactions:
            return f"No interactions found with {hcp_name} in the last {days} days."
        
        # Generate summary
        summary = f"Summary of interactions with {hcp_name} (Last {days} days):\n\n"
        
        # Count interaction types
        interaction_types = {}
        sentiments = {"positive": 0, "negative": 0, "neutral": 0}
        
        for interaction in recent_interactions:
            # Count types
            interaction_types[interaction.interaction_type] = interaction_types.get(interaction.interaction_type, 0) + 1
            
            # Count sentiments
            if interaction.sentiment:
                sentiment_key = interaction.sentiment.lower()
                if "positive" in sentiment_key:
                    sentiments["positive"] += 1
                elif "negative" in sentiment_key:
                    sentiments["negative"] += 1
                else:
                    sentiments["neutral"] += 1
        
        # Build summary
        summary += f"Total interactions: {len(recent_interactions)}\n"
        summary += f"Interaction types: {dict(interaction_types)}\n"
        summary += f"Sentiment breakdown: {sentiments}\n\n"
        
        # Latest interaction details
        latest = recent_interactions[0]
        summary += f"Latest interaction ({latest.created_at.strftime('%Y-%m-%d')}):\n"
        summary += f"- Type: {latest.interaction_type}\n"
        summary += f"- Notes: {latest.notes}\n"
        if latest.sentiment:
            summary += f"- Sentiment: {latest.sentiment}\n"
        if latest.follow_up:
            summary += f"- Follow-up needed: {latest.follow_up}\n"
        
        # Key themes/topics
        all_notes = " ".join([i.notes for i in recent_interactions])
        common_words = []
        if "pricing" in all_notes.lower():
            common_words.append("pricing discussions")
        if "diabetes" in all_notes.lower():
            common_words.append("diabetes treatments")
        if "sample" in all_notes.lower():
            common_words.append("sample requests")
        
        if common_words:
            summary += f"\nKey topics discussed: {', '.join(common_words)}"
        
        return summary
        
    except Exception as e:
        return f"Error generating summary: {str(e)}"
