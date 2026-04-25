from typing import Annotated, Dict

from fastapi import APIRouter, Depends

from app.api.deps import get_current_user
from app.services.assistant_service import career_advice, mock_interview_questions, resume_improvement_tips
from app.services.recommendation_service import get_recommendations_for_user

router = APIRouter(prefix="/assistant", tags=["assistant"])


@router.get("/career-advice")
async def get_career_advice(current_user: Annotated[Dict, Depends(get_current_user)]) -> Dict:
    recommendations = await get_recommendations_for_user(current_user)
    return career_advice(current_user["profile"], recommendations)


@router.get("/resume-tips")
async def get_resume_tips(current_user: Annotated[Dict, Depends(get_current_user)]) -> Dict:
    return {"tips": resume_improvement_tips(current_user["profile"])}


@router.get("/interview-questions")
async def get_interview_questions(current_user: Annotated[Dict, Depends(get_current_user)]) -> Dict:
    role = current_user["profile"].get("preferred_role", "Data Science")
    return {"role": role, "questions": mock_interview_questions(role)}
