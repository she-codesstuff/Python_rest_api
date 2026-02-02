from typing import List, Optional
from uuid import UUID, uuid4
from pydantic import BaseModel, Field
from enum import Enum

class Gender(str, Enum):
    male = "male"
    female = "female"

class Roles(str, Enum):
    patient = "Patient Name"
    family_guardian = "Caretaker"

class User(BaseModel):
    id: Optional[UUID] = Field(default_factory=uuid4)
    first_name: str
    last_name: str
    middle_name: Optional[str] = None
    gender: Gender
    roles: List[Roles]
