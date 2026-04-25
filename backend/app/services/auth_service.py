from datetime import datetime, timezone

from fastapi import HTTPException, status

from app.core.security import create_access_token, get_password_hash, verify_password
from app.db.database import get_database
from app.schemas.auth import LoginRequest, SignupRequest, TokenResponse
from app.utils.serializers import serialize_mongo


async def signup_user(payload: SignupRequest) -> TokenResponse:
    db = get_database()
    existing_user = await db["users"].find_one({"email": payload.email})
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")

    user_document = {
        "email": payload.email,
        "hashed_password": get_password_hash(payload.password),
        "profile": payload.profile.model_dump(),
        "saved_internships": [],
        "applied_internships": [],
        "clicks": [],
        "activities": [],
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    result = await db["users"].insert_one(user_document)
    access_token = create_access_token(str(result.inserted_id))
    return TokenResponse(access_token=access_token)


async def login_user(payload: LoginRequest) -> TokenResponse:
    db = get_database()
    user = await db["users"].find_one({"email": payload.email})
    if not user or not verify_password(payload.password, user["hashed_password"]):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    serialized = serialize_mongo(user)
    access_token = create_access_token(serialized["_id"])
    return TokenResponse(access_token=access_token)
