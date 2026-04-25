from datetime import datetime, timezone
from typing import Dict

from bson import ObjectId
from fastapi import HTTPException, status

from app.db.database import get_database
from app.schemas.user import ActivityRequest, UserProfilePayload
from app.utils.serializers import serialize_mongo


async def get_user_by_id(user_id: str) -> Dict:
    db = get_database()
    user = await db["users"].find_one({"_id": ObjectId(user_id)})
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return serialize_mongo(user)


async def update_user_profile(user_id: str, profile: UserProfilePayload) -> Dict:
    db = get_database()
    await db["users"].update_one(
        {"_id": ObjectId(user_id)},
        {"$set": {"profile": profile.model_dump()}},
    )
    return await get_user_by_id(user_id)


async def track_activity(user_id: str, payload: ActivityRequest) -> Dict:
    db = get_database()
    user = await get_user_by_id(user_id)
    update = {
        "$push": {
            "activities": {
                "internship_id": payload.internship_id,
                "event_type": payload.event_type,
                "timestamp": datetime.now(timezone.utc).isoformat(),
            }
        }
    }

    if payload.event_type == "click":
        update["$addToSet"] = {"clicks": payload.internship_id}
    elif payload.event_type == "save":
        update["$addToSet"] = {"saved_internships": payload.internship_id}
    elif payload.event_type == "apply":
        update["$addToSet"] = {"applied_internships": payload.internship_id}
    else:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Unsupported event type")

    await db["users"].update_one({"_id": ObjectId(user_id)}, update)
    return await get_user_by_id(user_id)
