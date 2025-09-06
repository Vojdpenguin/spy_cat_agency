from pydantic import BaseModel, Field
from typing import List, Optional
from uuid import UUID, uuid4


class TargetCreate(BaseModel):
    name: str = Field(..., example="Steal documents")
    country: str = Field(..., example="France")
    notes: Optional[str] = Field(None, example="Watch the target for 2 days")
    complete: bool = Field(default=False)


class TargetOut(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    name: str
    country: str
    notes: Optional[str]
    complete: bool

    model_config = {
        "from_attributes": True
    }


class MissionCreate(BaseModel):
    cat_id: Optional[UUID] = Field(None, example=uuid4())
    complete: bool = Field(default=False)
    targets: List[TargetCreate]


class MissionOut(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    cat_id: Optional[UUID]
    complete: bool
    targets: List[TargetOut]

    model_config = {
        "from_attributes": True
    }
