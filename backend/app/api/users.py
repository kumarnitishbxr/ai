from typing import Annotated, Dict

from fastapi import APIRouter, Depends

from app.api.deps import get_current_user
from app.schemas.user import ActivityRequest, UserProfilePayload, UserResponse
from app.services.user_service import track_activity, update_user_profile

router = APIRouter(prefix="/users", tags=["users"])


def to_user_response(user: Dict) -> UserResponse:
    return UserResponse(
        id=user["_id"],
        email=user["email"],
        profile=user["profile"],
        saved_internships=user.get("saved_internships", []),
        applied_internships=user.get("applied_internships", []),
        clicks=user.get("clicks", []),
    )


@router.get("/me", response_model=UserResponse)
async def get_me(current_user: Annotated[Dict, Depends(get_current_user)]) -> UserResponse:
    return to_user_response(current_user)


@router.put("/me", response_model=UserResponse)
async def update_me(
    payload: UserProfilePayload,
    current_user: Annotated[Dict, Depends(get_current_user)],
) -> UserResponse:
    updated_user = await update_user_profile(current_user["_id"], payload)
    return to_user_response(updated_user)


@router.post("/activity", response_model=UserResponse)
async def add_activity(
    payload: ActivityRequest,
    current_user: Annotated[Dict, Depends(get_current_user)],
) -> UserResponse:
    updated_user = await track_activity(current_user["_id"], payload)
    return to_user_response(updated_user)
