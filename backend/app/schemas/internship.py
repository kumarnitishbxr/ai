from typing import List

from pydantic import BaseModel, Field


class InternshipResponse(BaseModel):
    id: str = Field(alias="_id")
    title: str
    company: str
    skills_required: List[str]
    location: str
    stipend: str
    description: str
    role_category: str
    interests: List[str]
    popularity: float


class RecommendationResponse(BaseModel):
    internship: InternshipResponse
    score: float
    skill_match: float
    interest_match: float
    popularity_score: float
    collaborative_score: float
    explanation: str
    missing_skills: List[str]
