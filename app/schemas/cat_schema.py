from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID, uuid4


class CatCreate(BaseModel):
    name: str = Field(..., example="Whiskers")
    years_of_experience: int = Field(..., ge=0, example=3)
    breed: str = Field(..., example="Siamese")
    salary: int = Field(..., ge=0, example=500)


class CatUpdate(BaseModel):
    salary: int = Field(..., ge=0, example=600)


class CatOut(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    name: str
    years_of_experience: int
    breed: str
    salary: int

    model_config = {
        "from_attributes": True
    }