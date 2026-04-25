from collections import Counter
from typing import Dict, List

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from app.db.database import get_database
from app.utils.serializers import serialize_many


def build_user_text(profile: Dict) -> str:
    return " ".join(
        profile.get("skills", [])
        + profile.get("interests", [])
        + [profile.get("preferred_role", ""), profile.get("location_preference", "")]
    )


def build_internship_text(internship: Dict) -> str:
    return " ".join(
        internship.get("skills_required", [])
        + internship.get("interests", [])
        + [internship.get("role_category", ""), internship.get("description", "")]
    )


def collaborative_score_for_user(user: Dict, all_users: List[Dict], internship: Dict) -> float:
    current_skills = set(skill.lower() for skill in user["profile"].get("skills", []))
    internship_id = internship["_id"]
    similar_user_scores = []

    for other in all_users:
        if other["_id"] == user["_id"]:
            continue
        other_skills = set(skill.lower() for skill in other["profile"].get("skills", []))
        union = current_skills | other_skills
        similarity = len(current_skills & other_skills) / len(union) if union else 0
        engagement = 0
        if internship_id in other.get("saved_internships", []):
            engagement += 0.6
        if internship_id in other.get("applied_internships", []):
            engagement += 1.0
        if internship_id in other.get("clicks", []):
            engagement += 0.3
        if engagement:
            similar_user_scores.append(similarity * engagement)

    return min(sum(similar_user_scores), 1.0)


def explain_recommendation(profile: Dict, internship: Dict, missing_skills: List[str]) -> str:
    shared_skills = sorted(
        set(skill.lower() for skill in profile.get("skills", []))
        & set(skill.lower() for skill in internship.get("skills_required", []))
    )
    if shared_skills:
        reason = f"Recommended because you match {', '.join(shared_skills[:3])}"
    else:
        reason = f"Recommended because it aligns with your interest in {profile.get('preferred_role', 'internships')}"

    if missing_skills:
        reason += f". To improve fit, learn {', '.join(missing_skills[:2])}"
    return reason


def calculate_skill_gap(profile: Dict, internship: Dict) -> List[str]:
    user_skills = set(skill.lower() for skill in profile.get("skills", []))
    internship_skills = [skill.lower() for skill in internship.get("skills_required", [])]
    return [skill for skill in internship_skills if skill not in user_skills]


async def get_recommendations_for_user(user: Dict) -> List[Dict]:
    db = get_database()
    internships = serialize_many(await db["internships"].find({}).to_list(length=200))
    users = serialize_many(await db["users"].find({}).to_list(length=200))

    if not internships:
        return []

    user_profile = user["profile"]
    user_text = build_user_text(user_profile)
    internship_texts = [build_internship_text(internship) for internship in internships]
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform([user_text] + internship_texts)
    similarity_scores = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()

    results = []
    user_interests = set(item.lower() for item in user_profile.get("interests", []))
    search_history = Counter(activity["internship_id"] for activity in user.get("activities", []))

    for internship, skill_match in zip(internships, similarity_scores):
        internship_interests = set(item.lower() for item in internship.get("interests", []))
        interest_match = (
            len(user_interests & internship_interests) / len(internship_interests)
            if internship_interests
            else 0
        )
        popularity_score = float(internship.get("popularity", 0.5))
        collaborative_score = collaborative_score_for_user(user, users, internship)
        behavior_boost = min(search_history.get(internship["_id"], 0) * 0.05, 0.15)
        final_score = (
            (skill_match * 0.5)
            + (interest_match * 0.3)
            + (popularity_score * 0.2)
            + (collaborative_score * 0.15)
            + behavior_boost
        )
        missing_skills = calculate_skill_gap(user_profile, internship)
        explanation = explain_recommendation(user_profile, internship, missing_skills)
        results.append(
            {
                "internship": internship,
                "score": round(float(final_score), 4),
                "skill_match": round(float(skill_match), 4),
                "interest_match": round(float(interest_match), 4),
                "popularity_score": round(float(popularity_score), 4),
                "collaborative_score": round(float(collaborative_score), 4),
                "explanation": explanation,
                "missing_skills": missing_skills[:5],
            }
        )

    results.sort(key=lambda item: item["score"], reverse=True)
    return results[:10]


async def get_trending_internships() -> List[Dict]:
    db = get_database()
    internships = serialize_many(
        await db["internships"].find({}).sort("popularity", -1).limit(6).to_list(length=6)
    )
    return internships
