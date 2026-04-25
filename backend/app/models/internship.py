from typing import List, Optional

from pydantic import BaseModel, Field

from app.models.common import MongoBaseModel


class Internship(BaseModel):
    id: Optional[str] = Field(default=None, alias="_id")
    title: str
    company: str
    skills_required: List[str]
    location: str
    stipend: str
    description: str
    role_category: str
    interests: List[str] = Field(default_factory=list)
    popularity: float = 0.5


class InternshipInDB(MongoBaseModel):
    title: str
    company: str
    skills_required: List[str]
    location: str
    stipend: str
    description: str
    role_category: str
    interests: List[str] = Field(default_factory=list)
    popularity: float = 0.5
