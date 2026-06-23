from pydantic import BaseModel
from typing import Optional

class StudentCreate(BaseModel):
    name:   str
    course: str
    grade:  float = 0.0
    email:  str

class StudentUpdate(BaseModel):
    name:   Optional[str] = None
    course: Optional[str] = None
    grade:  Optional[float] = None

class StudentResponse(BaseModel):
    id:     int
    name:   str
    course: str
    grade:  float
    email:  str

    class Config:
        from_attributes = True
