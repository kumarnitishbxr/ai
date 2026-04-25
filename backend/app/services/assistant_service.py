from typing import Dict, List


def career_advice(profile: Dict, recommendations: List[Dict]) -> Dict:
    top_match = recommendations[0] if recommendations else None
    skills = profile.get("skills", [])
    interests = profile.get("interests", [])

    summary = (
        f"You are currently strongest for {profile.get('preferred_role', 'internship')} roles because your profile contains "
        f"{', '.join(skills[:3]) or 'early-stage skills'}."
    )

    next_steps = [
        "Complete one focused project that matches your preferred role.",
        "Keep your profile skills and resume projects aligned.",
        "Save and apply to relevant internships so the engine learns your preferences.",
    ]

    if top_match:
        next_steps[0] = f"Prioritize applying to {top_match['internship']['title']} roles with similar requirements."

    missing_skills = top_match["missing_skills"] if top_match else []
    if missing_skills:
        next_steps.append(f"Learn these missing skills next: {', '.join(missing_skills[:3])}.")

    return {
        "summary": summary,
        "focus_areas": interests[:4],
        "next_steps": next_steps,
    }


def resume_improvement_tips(profile: Dict) -> List[str]:
    tips = []
    if len(profile.get("projects", [])) < 2:
        tips.append("Add at least two project bullet points with measurable outcomes.")
    if len(profile.get("skills", [])) < 5:
        tips.append("List more technical skills relevant to your target internship track.")
    if not profile.get("education"):
        tips.append("Include degree, institution, and graduation year in the education section.")
    tips.append("Use action verbs such as built, deployed, analyzed, or optimized.")
    return tips


def mock_interview_questions(role: str) -> List[str]:
    role_lower = role.lower()
    if "ai" in role_lower or "ml" in role_lower:
        return [
            "How would you evaluate a recommendation model beyond accuracy?",
            "Explain the difference between TF-IDF similarity and embeddings.",
            "How would you handle noisy resume text in an NLP pipeline?",
        ]
    if "web" in role_lower:
        return [
            "How do you manage state in a React dashboard with multiple async data sources?",
            "What tradeoffs matter when designing a REST API for a job platform?",
            "How would you improve frontend performance for a card-heavy page?",
        ]
    return [
        "How would you clean and validate a messy dataset before analysis?",
        "Which metrics would you use to evaluate a ranking or prediction system?",
        "How would you present internship trend insights to a non-technical stakeholder?",
    ]
