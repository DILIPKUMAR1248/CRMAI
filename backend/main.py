from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from db import get_db, engine
from models import Base
import crud
import schemas
from langgraph_agent import process_message

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI-First CRM API",
    description="Healthcare Professional Interaction Management System",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "AI-First CRM API is running"}

@app.post("/chat", response_model=schemas.ChatResponse)
async def chat_endpoint(request: schemas.ChatRequest):
    """
    Process user message through AI agent and return response
    """
    try:
        result = process_message(request.message)
        
        # Convert interaction data if present
        interaction_response = None
        if result["interaction"]:
            from datetime import datetime
            interaction_response = schemas.HCPInteractionResponse(
                id=0,
                hcp_name=result["interaction"].get("hcp_name", ""),
                interaction_type=result["interaction"].get("interaction_type", ""),
                notes=result["interaction"].get("notes", ""),
                sentiment=result["interaction"].get("sentiment"),
                follow_up=result["interaction"].get("follow_up"),
                created_at=datetime.utcnow(),
                updated_at=None
            )
        
        return schemas.ChatResponse(
            response=result["response"],
            interaction=interaction_response
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")

@app.post("/interaction", response_model=schemas.HCPInteractionResponse)
def create_interaction_endpoint(
    interaction: schemas.HCPInteractionCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new HCP interaction manually
    """
    try:
        return crud.create_interaction(db, interaction)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/interactions", response_model=list[schemas.HCPInteractionResponse])
def get_all_interactions(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Get all HCP interactions
    """
    try:
        return crud.get_all_interactions(db, skip=skip, limit=limit)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/interactions/hcp/{hcp_name}", response_model=list[schemas.HCPInteractionResponse])
def get_interactions_by_hcp(
    hcp_name: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Get interactions for a specific HCP
    """
    try:
        return crud.get_interactions_by_hcp(db, hcp_name, skip=skip, limit=limit)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/interaction/{interaction_id}", response_model=schemas.HCPInteractionResponse)
def get_interaction(
    interaction_id: int,
    db: Session = Depends(get_db)
):
    """
    Get a specific interaction by ID
    """
    interaction = crud.get_interaction(db, interaction_id)
    if interaction is None:
        raise HTTPException(status_code=404, detail="Interaction not found")
    return interaction

@app.put("/interaction/{interaction_id}", response_model=schemas.HCPInteractionResponse)
def update_interaction(
    interaction_id: int,
    interaction: schemas.HCPInteractionUpdate,
    db: Session = Depends(get_db)
):
    """
    Update an existing interaction
    """
    db_interaction = crud.update_interaction(db, interaction_id, interaction)
    if db_interaction is None:
        raise HTTPException(status_code=404, detail="Interaction not found")
    return db_interaction

@app.delete("/interaction/{interaction_id}")
def delete_interaction(interaction_id: int, db: Session = Depends(get_db)):
    """
    Delete an interaction
    """
    db_interaction = crud.delete_interaction(db, interaction_id)
    if db_interaction is None:
        raise HTTPException(status_code=404, detail="Interaction not found")
    return {"message": "Interaction deleted successfully"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
