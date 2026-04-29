from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class HCPInteractionBase(BaseModel):
    hcp_name: str
    interaction_type: str
    notes: str
    sentiment: Optional[str] = None
    follow_up: Optional[str] = None

class HCPInteractionCreate(HCPInteractionBase):
    pass

class HCPInteractionUpdate(BaseModel):
    hcp_name: Optional[str] = None
    interaction_type: Optional[str] = None
    notes: Optional[str] = None
    sentiment: Optional[str] = None
    follow_up: Optional[str] = None

class HCPInteractionResponse(HCPInteractionBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str
    interaction: Optional[HCPInteractionResponse] = None
