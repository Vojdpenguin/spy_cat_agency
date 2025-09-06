from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID

from app.schemas.mission_schema import MissionOut, MissionCreate, TargetOut
from app.services.mission_service import (
    create_mission as create_mission_service,
    get_missions as get_missions_service,
    get_mission as get_mission_service,
    assign_cat_to_mission,
    update_target_notes as update_target_notes_service,
    complete_target as complete_target_service
)
from app.db.session import get_db

router = APIRouter(prefix="/missions", tags=["Missions"])

@router.post("/", response_model=MissionOut)
def create_mission(mission: MissionCreate, db: Session = Depends(get_db)):
    return create_mission_service(db, mission)

@router.get("/", response_model=list[MissionOut])
def list_missions(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_missions_service(db, skip=skip, limit=limit)

@router.get("/{mission_id}", response_model=MissionOut)
def get_mission(mission_id: UUID, db: Session = Depends(get_db)):
    mission = get_mission_service(db, mission_id)
    if not mission:
        raise HTTPException(status_code=404, detail="Mission not found")
    return mission

@router.put("/assign/{mission_id}/{cat_id}", response_model=MissionOut)
def assign_cat(mission_id: UUID, cat_id: UUID, db: Session = Depends(get_db)):
    return assign_cat_to_mission(db, mission_id, cat_id)

@router.put("/targets/{target_id}/notes", response_model=TargetOut)
def update_target_notes(target_id: UUID, notes: str, db: Session = Depends(get_db)):
    return update_target_notes_service(db, target_id, notes)

@router.put("/targets/{target_id}/complete", response_model=TargetOut)
def complete_target(target_id: UUID, db: Session = Depends(get_db)):
    return complete_target_service(db, target_id)
