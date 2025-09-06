from sqlalchemy.orm import Session
from app.db.models import Cat
from app.schemas.cat_schema import CatCreate


def create_cat(db: Session, cat: CatCreate):
    db_cat = Cat(
        name=cat.name,
        years_of_experience=cat.years_of_experience,
        breed=cat.breed,
        salary=cat.salary
    )
    db.add(db_cat)
    db.commit()
    db.refresh(db_cat)
    return db_cat


def get_cat(db: Session, cat_id: int):
    return db.query(Cat).filter(Cat.id == cat_id).first()


def get_cats(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Cat).offset(skip).limit(limit).all()


def update_cat_salary(db: Session, cat_id: int, salary: int):
    cat = db.query(Cat).filter(Cat.id == cat_id).first()
    if cat:
        cat.salary = salary
        db.commit()
        db.refresh(cat)
    return cat


def delete_cat(db: Session, cat_id: int):
    cat = db.query(Cat).filter(Cat.id == cat_id).first()
    if cat:
        db.delete(cat)
        db.commit()
    return cat
