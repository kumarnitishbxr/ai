from pydantic import BaseModel, EmailStr

from app.schemas.user import UserProfilePayload


class SignupRequest(BaseModel):
    email: EmailStr
    password: str
    profile: UserProfilePayload


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
