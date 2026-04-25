import json
from pathlib import Path

from app.core.security import get_password_hash
from app.db.database import get_database


async def seed_database() -> None:
    db = get_database()
    internships_collection = db["internships"]
    users_collection = db["users"]

    internship_count = await internships_collection.count_documents({})
    if internship_count == 0:
        dataset_path = Path(__file__).resolve().parents[2] / "data" / "internships.json"
        with dataset_path.open("r", encoding="utf-8") as file:
            internships = json.load(file)
        await internships_collection.insert_many(internships)

    user_count = await users_collection.count_documents({})
    if user_count == 0:
        mock_users = [
            {
                "email": "ai.student@example.com",
                "hashed_password": get_password_hash("Password@123"),
                "profile": {
                    "full_name": "Aarav Mehta",
                    "skills": ["Python", "Machine Learning", "NLP"],
                    "interests": ["artificial intelligence", "research"],
                    "experience_level": "Intermediate",
                    "preferred_role": "AI/ML",
                    "location_preference": "Remote",
                    "education": ["B.Tech Computer Science"],
                    "projects": ["Resume parser", "Movie recommender"],
                },
                "saved_internships": [],
                "applied_internships": [],
                "clicks": [],
                "activities": [],
            },
            {
                "email": "web.student@example.com",
                "hashed_password": get_password_hash("Password@123"),
                "profile": {
                    "full_name": "Neha Kapoor",
                    "skills": ["React", "JavaScript", "MongoDB"],
                    "interests": ["frontend", "web apps"],
                    "experience_level": "Intermediate",
                    "preferred_role": "Web Development",
                    "location_preference": "Hybrid",
                    "education": ["B.Sc Information Technology"],
                    "projects": ["Portfolio site", "Task manager"],
                },
                "saved_internships": [],
                "applied_internships": [],
                "clicks": [],
                "activities": [],
            },
        ]
        inserted = await users_collection.insert_many(mock_users)
        internships = await internships_collection.find({}).to_list(length=8)
        if internships and len(inserted.inserted_ids) >= 2:
            await users_collection.update_one(
                {"_id": inserted.inserted_ids[0]},
                {
                    "$set": {
                        "saved_internships": [str(internships[0]["_id"])],
                        "applied_internships": [str(internships[3]["_id"])],
                        "clicks": [str(internships[0]["_id"]), str(internships[6]["_id"])],
                    }
                },
            )
            await users_collection.update_one(
                {"_id": inserted.inserted_ids[1]},
                {
                    "$set": {
                        "saved_internships": [str(internships[1]["_id"])],
                        "applied_internships": [str(internships[5]["_id"])],
                        "clicks": [str(internships[1]["_id"]), str(internships[4]["_id"])],
                    }
                },
            )

    await internships_collection.create_index("title")
    await internships_collection.create_index("company")
    await internships_collection.create_index("skills_required")
    await users_collection.create_index("email", unique=True)
