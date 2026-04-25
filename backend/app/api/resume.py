from typing import Annotated, Dict

from bson import ObjectId
from fastapi import APIRouter, Depends, File, UploadFile

from app.api.deps import get_current_user
from app.db.database import get_database
from app.services.resume_service import extract_text_from_pdf, parse_resume

router = APIRouter(prefix="/resume", tags=["resume"])


@router.post("/upload")
async def upload_resume(
    file: UploadFile = File(...),
    current_user: Annotated[dict, Depends(get_current_user)] = None,
) -> Dict:
    content = await file.read()
    resume_text = extract_text_from_pdf(content)
    parsed_data = parse_resume(resume_text)

    updated_profile = {**current_user["profile"]}
    updated_profile["skills"] = sorted(
        set(updated_profile.get("skills", [])) | set(parsed_data["skills"])
    )
    updated_profile["education"] = parsed_data["education"]
    updated_profile["projects"] = parsed_data["projects"]
    updated_profile["extracted_resume_text"] = parsed_data["raw_text"]

    db = get_database()
    await db["users"].update_one(
        {"_id": ObjectId(current_user["_id"])},
        {"$set": {"profile": updated_profile}},
    )

    return {"message": "Resume parsed successfully", "data": parsed_data}
