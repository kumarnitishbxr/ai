from typing import Dict, List, Union


def interpret_search_query(query: str) -> Dict[str, Union[List[str], str]]:
    query_lower = query.lower()
    known_skills = [
        "python",
        "react",
        "javascript",
        "machine learning",
        "nlp",
        "mongodb",
        "fastapi",
        "data analysis",
        "sql",
        "docker",
    ]
    skills = [skill for skill in known_skills if skill in query_lower]
    location = "Remote" if "remote" in query_lower else ""

    if any(keyword in query_lower for keyword in ["ai", "ml", "machine learning", "nlp"]):
        role = "AI/ML"
    elif any(keyword in query_lower for keyword in ["web", "frontend", "react", "full stack"]):
        role = "Web Development"
    elif any(keyword in query_lower for keyword in ["data", "analytics", "sql"]):
        role = "Data Science"
    else:
        role = ""

    return {
        "skills": skills,
        "location": location,
        "role": role,
        "keywords": query.split(),
    }
