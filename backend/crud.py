from sqlalchemy.orm import Session
from models import HCPInteraction
from schemas import HCPInteractionCreate, HCPInteractionUpdate
from datetime import datetime

def create_interaction(db: Session, interaction: HCPInteractionCreate):
    db_interaction = HCPInteraction(**interaction.dict())
    db.add(db_interaction)
    db.commit()
    db.refresh(db_interaction)
    return db_interaction

def get_interaction(db: Session, interaction_id: int):
    return db.query(HCPInteraction).filter(HCPInteraction.id == interaction_id).first()

def get_interactions_by_hcp(db: Session, hcp_name: str, skip: int = 0, limit: int = 100):
    return db.query(HCPInteraction).filter(
        HCPInteraction.hcp_name.ilike(f"%{hcp_name}%")
    ).offset(skip).limit(limit).all()

def get_all_interactions(db: Session, skip: int = 0, limit: int = 100):
    return db.query(HCPInteraction).offset(skip).limit(limit).all()

def update_interaction(db: Session, interaction_id: int, interaction: HCPInteractionUpdate):
    db_interaction = db.query(HCPInteraction).filter(HCPInteraction.id == interaction_id).first()
    if db_interaction:
        for key, value in interaction.dict(exclude_unset=True).items():
            setattr(db_interaction, key, value)
        db_interaction.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(db_interaction)
    return db_interaction

def delete_interaction(db: Session, interaction_id: int):
    db_interaction = db.query(HCPInteraction).filter(HCPInteraction.id == interaction_id).first()
    if db_interaction:
        db.delete(db_interaction)
        db.commit()
    return db_interaction
