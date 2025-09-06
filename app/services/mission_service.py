from sqlalchemy.orm import Session
from app.db.models import Mission, Target
from app.schemas.mission_schema import MissionCreate


def create_mission(db: Session, mission: MissionCreate):
    db_mission = Mission(complete=False)

    if mission.cat_id:
        db_mission.cat_id = mission.cat_id

    for target in mission.targets:
        db_target = Target(
            name=target.name,
            country=target.country,
            notes=target.notes,
            complete=target.complete
        )
        db_mission.targets.append(db_target)

    db.add(db_mission)
    db.commit()
    db.refresh(db_mission)
    return db_mission


def get_mission(db: Session, mission_id: int):
    return db.query(Mission).filter(Mission.id == mission_id).first()


def get_missions(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Mission).offset(skip).limit(limit).all()


def assign_cat_to_mission(db: Session, mission_id: int, cat_id: int):
    mission = get_mission(db, mission_id)
    if mission and not mission.cat_id:
        mission.cat_id = cat_id
        db.commit()
        db.refresh(mission)
    return mission


def update_target_notes(db: Session, target_id: int, notes: str):
    target = db.query(Target).filter(Target.id == target_id).first()
    if target and not target.complete and not target.mission.complete:
        target.notes = notes
        db.commit()
        db.refresh(target)
    return target


def complete_target(db: Session, target_id: int):
    target = db.query(Target).filter(Target.id == target_id).first()
    if target:
        target.complete = True
        db.commit()
        if all(t.complete for t in target.mission.targets):
            target.mission.complete = True
            db.commit()
        db.refresh(target)
    return target
