from typing import Annotated, Dict, List

from fastapi import APIRouter, Depends, Query

from app.api.deps import get_current_user
from app.db.database import get_database
from app.services.recommendation_service import get_recommendations_for_user, get_trending_internships
from app.services.search_service import interpret_search_query
from app.utils.serializers import serialize_many

router = APIRouter(prefix="/internships", tags=["internships"])


@router.get("")
async def list_internships() -> List[Dict]:
    db = get_database()
    internships = await db["internships"].find({}).to_list(length=100)
    return serialize_many(internships)


@router.get("/trending")
async def trending_internships() -> List[Dict]:
    return await get_trending_internships()


@router.get("/recommendations")
async def recommendations(current_user: Annotated[Dict, Depends(get_current_user)]) -> List[Dict]:
    return await get_recommendations_for_user(current_user)


@router.get("/search")
async def search_internships(
    q: str = Query(..., min_length=2),
    current_user: Annotated[dict, Depends(get_current_user)] = None,
) -> Dict:
    db = get_database()
    intent = interpret_search_query(q)
    internships = serialize_many(await db["internships"].find({}).to_list(length=100))

    filtered = []
    for internship in internships:
        haystack = " ".join(
            internship["skills_required"] + internship["interests"] + [internship["title"], internship["description"]]
        ).lower()
        role_ok = not intent["role"] or internship["role_category"].lower() == str(intent["role"]).lower()
        location_ok = not intent["location"] or intent["location"].lower() in internship["location"].lower()
        skills_ok = not intent["skills"] or any(skill in haystack for skill in intent["skills"])
        keyword_ok = any(keyword.lower() in haystack for keyword in intent["keywords"])
        if role_ok and location_ok and (skills_ok or keyword_ok):
            filtered.append(internship)

    if current_user:
        recommendations = await get_recommendations_for_user(current_user)
        recommendation_lookup = {item["internship"]["_id"]: item["score"] for item in recommendations}
        filtered.sort(key=lambda item: recommendation_lookup.get(item["_id"], item["popularity"]), reverse=True)
    else:
        filtered.sort(key=lambda item: item["popularity"], reverse=True)

    return {"intent": intent, "results": filtered[:12]}
