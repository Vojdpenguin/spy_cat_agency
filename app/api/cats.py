from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID

from app.schemas.cat_schema import CatOut, CatCreate, CatUpdate
from app.services.cat_service import (
    create_cat as create_cat_service,
    get_cats as get_cats_service,
    get_cat as get_cat_service,
    update_cat_salary as update_cat_salary_service,
    delete_cat as delete_cat_service
)
from app.services.cat_api_client import validate_breed
from app.db.session import get_db

router = APIRouter(prefix="/cats", tags=["Cats"])

@router.post("/", response_model=CatOut)
def create_cat(cat: CatCreate, db: Session = Depends(get_db)):
    if not validate_breed(cat.breed):
        raise HTTPException(status_code=400, detail="Invalid cat breed")
    return create_cat_service(db, cat)

@router.get("/", response_model=list[CatOut])
def list_cats(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_cats_service(db, skip=skip, limit=limit)

@router.get("/{cat_id}", response_model=CatOut)
def get_cat(cat_id: UUID, db: Session = Depends(get_db)):
    cat = get_cat_service(db, cat_id)
    if not cat:
        raise HTTPException(status_code=404, detail="Cat not found")
    return cat

@router.put("/{cat_id}", response_model=CatOut)
def update_cat(cat_id: UUID, cat_update: CatUpdate, db: Session = Depends(get_db)):
    return update_cat_salary_service(db, cat_id, cat_update.salary)

@router.delete("/{cat_id}", response_model=CatOut)
def delete_cat(cat_id: UUID, db: Session = Depends(get_db)):
    return delete_cat_service(db, cat_id)
