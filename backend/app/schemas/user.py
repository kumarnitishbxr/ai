from typing import List, Optional

from pydantic import BaseModel, EmailStr, Field


class UserProfilePayload(BaseModel):
    full_name: str
    skills: List[str] = Field(default_factory=list)
    interests: List[str] = Field(default_factory=list)
    experience_level: str = "Beginner"
    preferred_role: str = "AI/ML"
    location_preference: str = "Remote"
    education: List[str] = Field(default_factory=list)
    projects: List[str] = Field(default_factory=list)
    extracted_resume_text: Optional[str] = None


class UserResponse(BaseModel):
    id: str
    email: EmailStr
    profile: UserProfilePayload
    saved_internships: List[str] = Field(default_factory=list)
    applied_internships: List[str] = Field(default_factory=list)
    clicks: List[str] = Field(default_factory=list)


class ActivityRequest(BaseModel):
    internship_id: str
    event_type: str
